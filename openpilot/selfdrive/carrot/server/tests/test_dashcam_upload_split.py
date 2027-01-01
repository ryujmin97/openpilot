import asyncio
import zipfile

import pytest
import zstandard as zstd

from openpilot.cereal import log
from openpilot.selfdrive.carrot.server.features.dashcam import upload_jobs as jobs
from openpilot.selfdrive.carrot.server.features.dashcam.rlog_split import split_rlog

SEGMENTS = ["00000001--abc--0", "00000001--abc--1", "00000001--abc--2"]


@pytest.fixture
def drive(monkeypatch, tmp_path):
  state = {"folders": [], "uploads": [], "fail": set(), "cancel": None}
  for segment in SEGMENTS:
    seg_dir = tmp_path / segment
    seg_dir.mkdir()
    (seg_dir / "rlog.zst").write_bytes(b"r" * 10)

  async def create_folder(name):
    state["folders"].append(name)
    return {"id": "dir1", "webViewLink": "https://drive/dir1"}

  async def upload_file(path, name, progress_cb=None, folder_id=None):
    if any(segment in name for segment in state["fail"]):
      raise RuntimeError("boom")
    with zipfile.ZipFile(path) as zf:
      state["uploads"].append((name, folder_id, zf.namelist()))
    progress_cb(10, 10)
    if state["cancel"]:
      state["cancel"]["cancel_requested"] = True
    return {"id": name, "name": name, "webViewLink": f"https://drive/{len(state['uploads'])}"}

  async def webhook(url, payload):
    return {"configured": False, "ok": False, "skipped": True}

  monkeypatch.setattr(jobs.gdrive_upload, "is_connected", lambda: True)
  monkeypatch.setattr(jobs.gdrive_upload, "create_upload_folder", create_folder)
  monkeypatch.setattr(jobs.gdrive_upload, "upload_file_resumable", upload_file)
  monkeypatch.setattr(jobs, "HAS_PARAMS", False)
  monkeypatch.setattr(jobs, "DASHCAM_UPLOAD_TMP_DIR", str(tmp_path / "tmp"))
  monkeypatch.setattr(jobs, "segment_dir", lambda s: str(tmp_path / s))
  monkeypatch.setattr(jobs, "segment_file_summary", lambda d: [{"name": "rlog.zst", "size": 10, "kind": "rlog"}])
  monkeypatch.setattr(jobs.upload, "upload_metadata", lambda params: {"carName": "car"})
  monkeypatch.setattr(jobs.upload, "discord_webhook_url", lambda params: "")
  monkeypatch.setattr(jobs.upload, "send_discord_webhook", webhook)
  monkeypatch.setattr(jobs, "upload_device_id", lambda meta: "dev")
  state["tmp"] = tmp_path / "tmp"
  return state


def test_each_segment_gets_own_zip_in_one_folder(drive):
  result = asyncio.run(jobs.run_upload_segments(SEGMENTS))
  assert result["ok"] and result["uploaded"] == 3
  assert len(drive["folders"]) == 1
  assert [u[1] for u in drive["uploads"]] == ["dir1"] * 3
  assert [u[2] for u in drive["uploads"]] == [[f"{s}/rlog.zst"] for s in SEGMENTS]
  assert result["remoteBasePath"] == "https://drive/dir1"
  assert len({r["remotePath"] for r in result["results"]}) == 3
  assert list(drive["tmp"].iterdir()) == []


def test_single_segment_makes_no_folder(drive):
  result = asyncio.run(jobs.run_upload_segments(SEGMENTS[:1]))
  assert drive["folders"] == [] and drive["uploads"][0][1] is None
  assert result["remoteBasePath"] == "https://drive/1"


def test_one_failure_keeps_the_others(drive):
  drive["fail"] = {SEGMENTS[1]}
  result = asyncio.run(jobs.run_upload_segments(SEGMENTS))
  assert not result["ok"] and result["uploaded"] == 2 and result["error"] == "boom"
  assert [r["ok"] for r in result["results"]] == [True, False, True]


def test_cancel_reports_uploaded_segments(drive):
  job = jobs.create_job(SEGMENTS)
  drive["cancel"] = job
  asyncio.run(jobs.run_job(job))
  assert job["status"] == "canceled"
  assert job["result"]["uploaded"] == 1 and job["result"]["total"] == 3
  assert job["result"]["remoteBasePath"] == "https://drive/dir1"


def write_rlog(path, seconds, car_params_at=(1,)):
  def message(second, which):
    event = log.Event.new_message(logMonoTime=int((1000 + second) * 1e9))
    event.init(which)
    return event.to_bytes()

  data = [message(-600, "initData"), message(0, "sentinel")]
  for second in range(1, seconds):
    data.append(message(second, "carState"))
    if second in car_params_at:
      data.append(message(second, "carParams"))
  path.write_bytes(zstd.ZstdCompressor().compress(b"".join(data)))


def read_rlog(path):
  with open(path, "rb") as f:
    data = zstd.ZstdDecompressor().stream_reader(f).read()
  return [(e.which(), e.logMonoTime / 1e9 - 1000) for e in log.Event.read_multiple_bytes(data)]


def test_split_rlog_at_30_seconds(tmp_path):
  write_rlog(tmp_path / "rlog.zst", 60)
  first, second = [read_rlog(p) for p in split_rlog(str(tmp_path / "rlog.zst"), str(tmp_path))]
  assert [t for w, t in first if w == "carState"] == list(range(1, 30))
  assert [t for w, t in second if w == "carState"] == list(range(30, 60))
  assert [w for w, _ in second[:2]] == ["initData", "carParams"]


def test_short_or_broken_rlog_is_not_split(tmp_path):
  write_rlog(tmp_path / "rlog.zst", 20)
  assert split_rlog(str(tmp_path / "rlog.zst"), str(tmp_path)) is None
  (tmp_path / "bad").write_bytes(b"r" * 10)
  with pytest.raises(Exception):
    split_rlog(str(tmp_path / "bad"), str(tmp_path))


def test_one_segment_becomes_two_zips_in_a_folder(drive, tmp_path):
  write_rlog(tmp_path / SEGMENTS[0] / "rlog.zst", 60)
  result = asyncio.run(jobs.run_upload_segments(SEGMENTS[:1]))
  assert result["ok"] and len(drive["folders"]) == 1
  assert [u[0].rsplit("_", 1)[1] for u in drive["uploads"]] == ["part1.zip", "part2.zip"]
  assert [u[2] for u in drive["uploads"]] == [[f"{SEGMENTS[0]}/rlog_{n}.zst"] for n in (1, 2)]
  assert result["remoteBasePath"] == "https://drive/dir1"
  assert list(drive["tmp"].iterdir()) == []
