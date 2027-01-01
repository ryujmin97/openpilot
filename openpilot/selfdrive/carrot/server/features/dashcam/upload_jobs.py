from __future__ import annotations

import asyncio
import os
import shutil
import tempfile
import time
import uuid
import zipfile
from collections import deque
from datetime import datetime
from typing import Any

from openpilot.selfdrive.carrot import gdrive_upload
from openpilot.selfdrive.carrot.web_upload import upload_device_id

from ...config import DASHCAM_UPLOAD_TMP_DIR
from ...services.params import HAS_PARAMS, Params
from . import upload
from .catalog import segment_file_summary
from .paths import route_name, segment_dir, segment_index
from .rlog_split import split_rlog


UPLOAD_JOB_KEEP_COUNT = 12
UPLOAD_JOB_MAX_LOG_CHARS = 60000
UPLOAD_JOB_STALE_SECONDS = 30 * 60
UPLOAD_PHASE_QUEUED = "queued"
UPLOAD_PHASE_PREPARING = "preparing"
UPLOAD_PHASE_UPLOADING = "uploading"
UPLOAD_PHASE_NOTIFYING = "notifying"
UPLOAD_PHASE_CANCELING = "canceling"
UPLOAD_PHASE_COMPLETE = "complete"
UPLOAD_PHASE_CANCELED = "canceled"
UPLOAD_PHASE_FAILED = "failed"
UPLOAD_PREPARING_END_PERCENT = 8
UPLOAD_TRANSFERRING_END_PERCENT = 97
UPLOAD_NOTIFYING_START_PERCENT = 98
UPLOAD_NOTIFYING_END_PERCENT = 99
UPLOAD_PHASES = frozenset({
  UPLOAD_PHASE_QUEUED,
  UPLOAD_PHASE_PREPARING,
  UPLOAD_PHASE_UPLOADING,
  UPLOAD_PHASE_NOTIFYING,
  UPLOAD_PHASE_CANCELING,
  UPLOAD_PHASE_COMPLETE,
  UPLOAD_PHASE_CANCELED,
  UPLOAD_PHASE_FAILED,
})
_jobs: dict[str, dict[str, Any]] = {}


class UploadCanceled(Exception):
  pass


def jobs() -> dict[str, dict[str, Any]]:
  return _jobs


def running_job() -> dict[str, Any] | None:
  expire_stale_jobs()
  for job in _jobs.values():
    if job.get("status") == "running":
      return job
  return None


def touch(job: dict[str, Any]) -> None:
  job["updated_at"] = time.time()  # noqa: TID251
  job["_activity_at"] = time.monotonic()


def append(job: dict[str, Any], text: Any) -> None:
  if text is None:
    return
  chunk = str(text).replace("\r\n", "\n").replace("\r", "\n")
  if not chunk:
    return
  cur = job.get("log") or ""
  if cur and not cur.endswith("\n") and not chunk.startswith("\n"):
    cur += "\n"
  job["log"] = (cur + chunk)[-UPLOAD_JOB_MAX_LOG_CHARS:]
  touch(job)


def progress(
  job: dict[str, Any],
  *,
  message: str | None = None,
  current: int | None = None,
  total: int | None = None,
  percent: int | None = None,
  phase: str | None = None,
  phase_current: int | None = None,
  phase_total: int | None = None,
  bytes_current: int | None = None,
  bytes_total: int | None = None,
  bytes_per_second: int | None = None,
) -> None:
  changed = False
  if message is not None:
    normalized_message = str(message)
    changed = changed or job.get("message") != normalized_message
    job["message"] = normalized_message
  if phase is not None:
    normalized_phase = str(phase).strip().lower()
    if normalized_phase not in UPLOAD_PHASES:
      raise ValueError(f"unsupported upload phase: {phase}")
    changed = changed or job.get("phase") != normalized_phase
    job["phase"] = normalized_phase
  if current is not None:
    normalized_current = max(0, int(current))
    changed = changed or job.get("step_current") != normalized_current
    job["step_current"] = normalized_current
  if total is not None:
    normalized_total = max(0, int(total))
    changed = changed or job.get("step_total") != normalized_total
    job["step_total"] = normalized_total
  if phase_current is not None:
    normalized_phase_current = max(0, int(phase_current))
    changed = changed or job.get("phase_current") != normalized_phase_current
    job["phase_current"] = normalized_phase_current
  if phase_total is not None:
    normalized_phase_total = max(0, int(phase_total))
    changed = changed or job.get("phase_total") != normalized_phase_total
    job["phase_total"] = normalized_phase_total
  if bytes_current is not None:
    normalized_bytes_current = max(0, int(bytes_current))
    changed = changed or job.get("bytes_current") != normalized_bytes_current
    job["bytes_current"] = normalized_bytes_current
  if bytes_total is not None:
    normalized_bytes_total = max(0, int(bytes_total))
    changed = changed or job.get("bytes_total") != normalized_bytes_total
    job["bytes_total"] = normalized_bytes_total
  if bytes_per_second is not None:
    normalized_bytes_per_second = max(0, int(bytes_per_second))
    changed = changed or job.get("bytes_per_second") != normalized_bytes_per_second
    job["bytes_per_second"] = normalized_bytes_per_second
  if percent is None:
    percent = job.get("progress")
  if percent is not None:
    normalized_percent = int(max(0, min(100, round(float(percent)))))
    previous_percent = job.get("progress")
    if isinstance(previous_percent, (int, float)) and job.get("status") == "running":
      normalized_percent = max(int(previous_percent), normalized_percent)
    changed = changed or previous_percent != normalized_percent
    job["progress"] = normalized_percent
  if changed:
    job["revision"] = max(0, int(job.get("revision") or 0)) + 1
  touch(job)


def is_cancel_requested(job: dict[str, Any] | None) -> bool:
  return bool(job and job.get("cancel_requested"))


def ensure_not_canceled(job: dict[str, Any] | None) -> None:
  if is_cancel_requested(job):
    raise UploadCanceled("upload canceled")


def cancel_job(job_id: str) -> dict[str, Any]:
  job = _jobs.get(job_id)
  if not job:
    return {"ok": False, "error": "job not found"}
  if job.get("status") in ("done", "failed", "canceled"):
    return {"ok": True, "already_done": True, **snapshot(job)}
  job["cancel_requested"] = True
  progress(job, message="Canceling upload", phase=UPLOAD_PHASE_CANCELING)
  append(job, "Cancel requested")
  return {"ok": True, **snapshot(job)}


def snapshot(job: dict[str, Any]) -> dict[str, Any]:
  return {
    "ok": True,
    "id": job["id"],
    "action": job["action"],
    "status": job["status"],
    "done": job["status"] in ("done", "failed", "canceled"),
    "cancel_requested": bool(job.get("cancel_requested")),
    "log": job.get("log") or "",
    "progress": job.get("progress"),
    "revision": max(0, int(job.get("revision") or 0)),
    "phase": job.get("phase") or UPLOAD_PHASE_QUEUED,
    "message": job.get("message") or "",
    "step_current": job.get("step_current"),
    "step_total": job.get("step_total"),
    "phase_current": job.get("phase_current"),
    "phase_total": job.get("phase_total"),
    "bytes_current": job.get("bytes_current"),
    "bytes_total": job.get("bytes_total"),
    "bytes_per_second": job.get("bytes_per_second"),
    "error": job.get("error"),
    "created_at": job.get("created_at"),
    "updated_at": job.get("updated_at"),
    "result": job.get("result"),
  }


def finish(
  job: dict[str, Any],
  *,
  ok: bool,
  result: dict[str, Any] | None = None,
  error: str | None = None,
  status: str | None = None,
) -> None:
  final_status = status or ("done" if ok else "failed")
  job["status"] = final_status
  job["phase"] = (
    UPLOAD_PHASE_CANCELED
    if final_status == "canceled"
    else UPLOAD_PHASE_COMPLETE
    if ok
    else UPLOAD_PHASE_FAILED
  )
  job["result"] = result or {"ok": bool(ok)}
  job["error"] = error or (None if ok else job["result"].get("error"))
  if ok:
    job["progress"] = 100
    job["phase_current"] = 1
    job["phase_total"] = 1
  job["revision"] = max(0, int(job.get("revision") or 0)) + 1
  touch(job)
  prune()


def fail_running_job(job: dict[str, Any], error: str) -> None:
  if job.get("status") != "running":
    return
  results = list(job.get("partial_results") or [])
  uploaded = sum(1 for item in results if item.get("ok"))
  total = len(job.get("segments") or [])
  result = {
    "ok": False,
    "error": error,
    "uploaded": uploaded,
    "total": total,
    "results": results,
    "message": f"Upload failed: {error}",
  }
  append(job, f"FAILED: {error}")
  finish(job, ok=False, result=result, error=error)


def expire_stale_jobs(now: float | None = None) -> None:
  current = time.monotonic() if now is None else float(now)
  for job in list(_jobs.values()):
    if job.get("status") != "running":
      continue
    task = job.get("_task")
    task_done = task is not None and task.done()
    activity_at = float(job.get("_activity_at") or current)
    inactive = current - activity_at >= UPLOAD_JOB_STALE_SECONDS
    if not task_done and not inactive:
      continue
    if task is not None and not task.done():
      task.cancel()
    stale_minutes = max(1, round(UPLOAD_JOB_STALE_SECONDS / 60))
    reason = (
      "upload task ended without a final state"
      if task_done
      else f"upload job expired after {stale_minutes} minutes without activity"
    )
    fail_running_job(job, reason)


def prune() -> None:
  finished = [job for job in _jobs.values() if job.get("status") in ("done", "failed", "canceled")]
  if len(finished) <= UPLOAD_JOB_KEEP_COUNT:
    return
  finished.sort(key=lambda job: float(job.get("updated_at") or 0), reverse=True)
  for old in finished[UPLOAD_JOB_KEEP_COUNT:]:
    _jobs.pop(old["id"], None)


def cleanup_stale_upload_tmp_dirs() -> None:
  """전원 차단 등 비정상 종료로 DASHCAM_UPLOAD_TMP_DIR에 남은 이전 zip
  스테이징 폴더(carrot_dashcam_*)를 정리한다.

  정상 종료 경로는 이미 run_upload_segments()의 finally에서
  shutil.rmtree(tmp_dir)로 자기 자신의 스테이징 폴더를 지우므로, 여기서
  지우는 대상은 그 경로를 타지 못한 잔존물뿐이다(강제 종료/전원 차단,
  FINDINGS.md 핵심 발견 56 계속). 새 업로드 시작 시점에만(create_job())
  실행 중인 작업이 없을 때 호출하고, 무활동 만료 시간
  (UPLOAD_JOB_STALE_SECONDS)보다 오래된 폴더만 지운다 -- 방금 다른
  프로세스가 만들고 있는 중인 폴더를 실수로 건드리지 않기 위함이다.
  """
  try:
    entries = os.scandir(DASHCAM_UPLOAD_TMP_DIR)
  except OSError:
    return
  now = time.time()  # noqa: TID251
  with entries:
    for entry in entries:
      if not entry.name.startswith("carrot_dashcam_"):
        continue
      try:
        if not entry.is_dir(follow_symlinks=False):
          continue
        age = now - entry.stat(follow_symlinks=False).st_mtime
      except OSError:
        continue
      if age >= UPLOAD_JOB_STALE_SECONDS:
        shutil.rmtree(entry.path, ignore_errors=True)


def create_job(segments: list[str]) -> dict[str, Any]:
  if running_job() is None:
    cleanup_stale_upload_tmp_dirs()
  job_id = uuid.uuid4().hex[:12]
  now = time.time()  # noqa: TID251
  job = {
    "id": job_id,
    "action": "dashcam_upload",
    "segments": list(segments),
    "status": "running",
    "log": "",
    "progress": 0,
    "revision": 0,
    "phase": UPLOAD_PHASE_QUEUED,
    "message": "",
    "step_current": 0,
    "step_total": len(segments),
    "phase_current": 0,
    "phase_total": len(segments),
    "bytes_current": 0,
    "bytes_total": 0,
    "bytes_per_second": 0,
    "error": None,
    "result": None,
    "cancel_requested": False,
    "created_at": now,
    "updated_at": now,
    "_activity_at": time.monotonic(),
  }
  _jobs[job_id] = job
  prune()
  return job


def start_job(job: dict[str, Any]) -> asyncio.Task:
  task = asyncio.create_task(run_job(job))
  job["_task"] = task

  def finalize_task(done_task: asyncio.Task) -> None:
    if job.get("_task") is done_task:
      job.pop("_task", None)
    if job.get("status") != "running":
      return
    if done_task.cancelled():
      error = "upload task canceled before completion"
    else:
      exception = done_task.exception()
      error = str(exception) if exception else "upload task ended without a final state"
    fail_running_job(job, error)

  task.add_done_callback(finalize_task)
  return task


async def run_upload_segments(segments: list[str], job: dict[str, Any] | None = None) -> dict[str, Any]:
  """세그먼트마다 zip(qcamera/rlog)을 따로 만들어 Google Drive에 업로드한다.

  60초 rlog는 30초씩 나눠 zip 2개(part1에 qcamera 포함)로 올린다.
  zip이 2개 이상이면 날짜_시간 이름의 하위 폴더를 만들어 그 안에 올린다.
  성공/실패는 세그먼트 단위다. 한 세그먼트가 실패해도 나머지는 계속 올리고,
  취소하면 이미 올라간 zip은 Drive에 남는다.
  """
  params = Params() if HAS_PARAMS else None

  if not gdrive_upload.is_connected():
    raise RuntimeError("Google Drive가 연결되어 있지 않습니다. 로그탭 설정에서 Drive를 먼저 연결하세요.")

  meta = upload.upload_metadata(params)
  device_id = upload_device_id(meta)
  car_selected = meta.get("carName") or "none"
  storage_label = f"{car_selected}_{device_id}".strip().replace(" ", "_") or "unknown"

  total = len(segments)
  if job:
    job["upload_target"] = "gdrive"
    job["partial_results"] = []
    progress(
      job,
      message="Preparing upload",
      current=0,
      total=total,
      percent=0,
      phase=UPLOAD_PHASE_PREPARING,
      phase_current=0,
      phase_total=total,
    )

  ensure_not_canceled(job)

  # Gather segment file lists in parallel with bounded concurrency (unchanged
  # from the pre-Drive implementation: reading directory entries/sizes is
  # cheap but still worth not serializing across many segments).
  try:
    concurrency = max(1, min(6, int(os.environ.get("CARROT_WEB_UPLOAD_CONCURRENCY", "3") or "3")))
  except Exception:
    concurrency = 3

  prepare_sem = asyncio.Semaphore(concurrency)

  async def prepare_one(idx0: int, segment: str) -> tuple[int, list[Any], Exception | None]:
    try:
      async with prepare_sem:
        return idx0, await asyncio.to_thread(segment_file_summary, segment_dir(segment)), None
    except Exception as exc:
      return idx0, [], exc

  prepared: list[tuple[list[Any], Exception | None] | None] = [None] * total
  prepared_count = 0
  prepare_tasks = [
    asyncio.create_task(prepare_one(idx0, segment))
    for idx0, segment in enumerate(segments)
  ]
  try:
    for prepare_task in asyncio.as_completed(prepare_tasks):
      idx0, files, prepare_error = await prepare_task
      prepared[idx0] = (files, prepare_error)
      prepared_count += 1
      ensure_not_canceled(job)
      if job:
        prepare_percent = (
          round((prepared_count / total) * UPLOAD_PREPARING_END_PERCENT)
          if total > 0
          else UPLOAD_PREPARING_END_PERCENT
        )
        progress(
          job,
          message=f"Prepared {prepared_count}/{total}",
          current=prepared_count,
          total=total,
          percent=prepare_percent,
          phase=UPLOAD_PHASE_PREPARING,
          phase_current=prepared_count,
          phase_total=total,
        )
  except BaseException:
    for prepare_task in prepare_tasks:
      if not prepare_task.done():
        prepare_task.cancel()
    await asyncio.gather(*prepare_tasks, return_exceptions=True)
    raise

  normalized_prepared = [
    item if item is not None else ([], RuntimeError("segment preparation did not complete"))
    for item in prepared
  ]
  total_bytes = sum(
    max(0, int(item.get("size") or 0))
    for files, error in normalized_prepared
    if error is None
    for item in files
  )
  if total_bytes <= 0:
    raise RuntimeError("업로드할 파일이 없습니다 (선택한 세그먼트에서 qcamera/rlog를 찾지 못함)")

  if job:
    progress(
      job,
      message="Compressing segments",
      current=total,
      total=total,
      percent=UPLOAD_PREPARING_END_PERCENT,
      phase=UPLOAD_PHASE_PREPARING,
      phase_current=total,
      phase_total=total,
    )

  ensure_not_canceled(job)

  timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
  # [155차] /tmp(tmpfs, 콤마 기기 150M 고정)가 아니라 /data 하위(여유 수십 GB)에
  # zip을 스테이징한다(FINDINGS.md 핵심 발견 56). zip은 올린 직후 지운다.
  os.makedirs(DASHCAM_UPLOAD_TMP_DIR, exist_ok=True)

  folder_id = None
  folder_link = ""

  async def ensure_folder() -> None:
    nonlocal folder_id, folder_link
    if folder_id:
      return
    folder = await gdrive_upload.create_upload_folder(timestamp)
    new_id = str(folder.get("id") or "")
    if not new_id:
      raise RuntimeError("Drive 폴더를 만들지 못했습니다")
    folder_id = new_id
    folder_link = str(folder.get("webViewLink") or "")
    if job:
      job["remote_base_path"] = folder_link
      job["upload_meta"] = meta

  if total > 1:
    await ensure_folder()

  if job:
    progress(
      job,
      message="Uploading to Google Drive",
      current=0,
      total=total,
      percent=UPLOAD_PREPARING_END_PERCENT,
      phase=UPLOAD_PHASE_UPLOADING,
      phase_current=0,
      phase_total=total_bytes,
      bytes_current=0,
      bytes_total=total_bytes,
      bytes_per_second=0,
    )

  speed_samples: deque[tuple[float, int]] = deque([(time.monotonic(), 0)])
  transfer_span = UPLOAD_TRANSFERRING_END_PERCENT - UPLOAD_PREPARING_END_PERCENT
  done_bytes = 0

  def report_bytes(sent: int) -> None:
    if not job:
      return
    now = time.monotonic()
    speed_samples.append((now, sent))
    while len(speed_samples) > 2 and now - speed_samples[0][0] > 3.0:
      speed_samples.popleft()
    sample_time, sample_bytes = speed_samples[0]
    elapsed = max(0.001, now - sample_time)
    percent = UPLOAD_PREPARING_END_PERCENT + round(sent / total_bytes * transfer_span)
    progress(
      job,
      percent=min(UPLOAD_TRANSFERRING_END_PERCENT, percent),
      phase=UPLOAD_PHASE_UPLOADING,
      phase_current=sent,
      phase_total=total_bytes,
      bytes_current=sent,
      bytes_total=total_bytes,
      bytes_per_second=max(0, round((sent - sample_bytes) / elapsed)),
    )

  async def upload_one(segment: str, files: list[Any]) -> dict[str, Any]:
    nonlocal done_bytes
    if not files:
      raise RuntimeError("qcamera/rlog를 찾지 못했습니다")
    seg_bytes = sum(max(0, int(item.get("size") or 0)) for item in files)
    tmp_dir = tempfile.mkdtemp(prefix="carrot_dashcam_", dir=DASHCAM_UPLOAD_TMP_DIR)

    def build_zips() -> list[tuple[str, str]]:
      # ZIP_STORED (무압축): qcamera와 rlog는 이미 압축돼 있어 콤마 기기 CPU를 아낀다.
      seg_dir = segment_dir(segment)
      sources = [(str(item["name"]), os.path.join(seg_dir, str(item["name"]))) for item in files]
      parts = [sources]
      rlog = next((item for item in files if item.get("kind") == "rlog"), None)
      if rlog is not None:
        try:
          halves = split_rlog(os.path.join(seg_dir, str(rlog["name"])), tmp_dir)
        except Exception as exc:
          halves = None
          if job:
            append(job, f"{segment}: rlog split failed, uploading whole file ({exc})")
        if halves:
          others = [source for source in sources if source[0] != rlog["name"]]
          parts = [others + [("rlog_1.zst", halves[0])], [("rlog_2.zst", halves[1])]]

      zips = []
      for number, members in enumerate(parts, 1):
        suffix = f"_part{number}" if len(parts) > 1 else ""
        zip_filename = f"{storage_label}_{timestamp}_{segment}{suffix}.zip"
        zip_path = os.path.join(tmp_dir, zip_filename)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_STORED) as zf:
          for name, path in members:
            zf.write(path, arcname=f"{segment}/{name}")
        zips.append((zip_path, zip_filename))
      return zips

    try:
      zips = await asyncio.to_thread(build_zips)
      ensure_not_canceled(job)
      if len(zips) > 1:
        await ensure_folder()
      zip_total = sum(os.path.getsize(path) for path, _ in zips) or 1
      zip_done = 0
      uploaded: list[dict[str, Any]] = []
      for zip_path, zip_filename in zips:
        ensure_not_canceled(job)
        zip_size = os.path.getsize(zip_path)

        def on_upload_progress(sent: int, size: int, offset: int = zip_done, length: int = zip_size) -> None:
          # gdrive_upload calls this synchronously from inside its chunk loop;
          # raising here (e.g. via ensure_not_canceled) aborts the upload in place.
          ensure_not_canceled(job)
          ratio = min(1.0, sent / size) if size > 0 else 0.0
          report_bytes(done_bytes + round(seg_bytes * (offset + length * ratio) / zip_total))

        drive_result = await gdrive_upload.upload_file_resumable(
          zip_path, zip_filename, progress_cb=on_upload_progress, folder_id=folder_id,
        )
        if not drive_result.get("id"):
          raise RuntimeError("Drive가 파일 ID를 돌려주지 않았습니다")
        uploaded.append(drive_result)
        zip_done += zip_size
      return uploaded[0]
    finally:
      done_bytes += seg_bytes
      shutil.rmtree(tmp_dir, ignore_errors=True)

  results: list[dict[str, Any]] = []
  if job:
    job["partial_results"] = results
  for idx0, segment in enumerate(segments):
    ensure_not_canceled(job)
    files, prepare_error = normalized_prepared[idx0]
    entry = {
      "segment": segment,
      "route": route_name(segment),
      "segmentIndex": segment_index(segment),
      "ok": False,
      "remotePath": "",
      "files": files,
    }
    try:
      if prepare_error is not None:
        raise prepare_error
      drive_result = await upload_one(segment, files)
      entry["ok"] = True
      entry["remotePath"] = str(drive_result.get("webViewLink") or "")
      entry["driveFileId"] = drive_result.get("id")
      entry["driveFileName"] = drive_result.get("name")
    except UploadCanceled:
      raise
    except Exception as exc:
      entry["error"] = str(exc)
      if job:
        append(job, f"FAILED {segment}: {exc}")
    results.append(entry)
    if job:
      progress(job, current=len(results), total=total)

  ensure_not_canceled(job)

  web_link = folder_link or (str(results[0].get("remotePath") or "") if total == 1 else "")
  uploaded_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  ok_count = sum(1 for item in results if item["ok"])
  response_payload = {
    "ok": ok_count == len(results),
    "uploaded": ok_count,
    "total": len(results),
    "uploadedAt": uploaded_at,
    "target": "gdrive",
    "deviceId": device_id,
    "remoteBasePath": web_link,
    "meta": meta,
    "results": results,
    "message": f"{ok_count}/{len(results)} uploaded to Google Drive",
    "driveFolderId": folder_id or "",
  }
  if ok_count < len(results):
    response_payload["error"] = next(item["error"] for item in results if not item["ok"])
  response_payload["shareText"] = upload.upload_share_text(response_payload)

  if job:
    progress(
      job,
      message="Sending notification",
      current=total,
      total=total,
      percent=UPLOAD_NOTIFYING_START_PERCENT,
      phase=UPLOAD_PHASE_NOTIFYING,
      phase_current=0,
      phase_total=1,
    )

  ensure_not_canceled(job)
  response_payload["discord"] = await upload.send_discord_webhook(
    upload.discord_webhook_url(params),
    response_payload,
  )

  if job:
    progress(
      job,
      message="Finalizing upload",
      current=total,
      total=total,
      percent=UPLOAD_NOTIFYING_END_PERCENT,
      phase=UPLOAD_PHASE_NOTIFYING,
      phase_current=1,
      phase_total=1,
    )
  return response_payload


async def run_job(job: dict[str, Any]) -> None:
  try:
    result = await run_upload_segments(list(job.get("segments") or []), job)
    finish(job, ok=bool(result.get("ok")), result=result)
  except UploadCanceled as exc:
    results = list(job.get("partial_results") or [])
    uploaded_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ok_count = sum(1 for item in results if item.get("ok"))
    total = len(job.get("segments") or [])
    result = {
      "ok": False,
      "canceled": True,
      "uploaded": ok_count,
      "total": total,
      "uploadedAt": uploaded_at,
      "target": job.get("upload_target") or "carrot",
      "remoteBasePath": job.get("remote_base_path") or "",
      "meta": job.get("upload_meta") or {},
      "results": results,
      "message": f"Canceled {ok_count}/{total}",
      "error": str(exc),
    }
    result["shareText"] = upload.upload_share_text(result)
    append(job, "CANCELED")
    progress(job, message="Upload canceled", percent=0, phase=UPLOAD_PHASE_CANCELED)
    finish(job, ok=False, result=result, error=str(exc), status="canceled")
  except Exception as exc:
    result = {"ok": False, "error": str(exc)}
    append(job, f"FAILED: {exc}")
    finish(job, ok=False, result=result, error=str(exc))
