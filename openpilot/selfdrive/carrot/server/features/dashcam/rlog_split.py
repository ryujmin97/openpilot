"""전송용: 60초 rlog를 앞/뒤 30초 두 파일로 나눈다. 녹화 파일은 건드리지 않는다."""
from __future__ import annotations

import bz2
import os
import struct

import zstandard as zstd

from openpilot.cereal import log

SPLIT_SECONDS = 30
COMPRESSION_LEVEL = 10


def _read(path: str) -> bytes:
  with open(path, "rb") as f:
    if path.endswith(".zst"):
      return zstd.ZstdDecompressor().stream_reader(f, read_across_frames=True).read()
    data = f.read()
  return bz2.decompress(data) if path.endswith(".bz2") else data


def _messages(data: bytes):
  """capnp 스트림을 메시지 원본 바이트 단위로 자른다."""
  offset = 0
  while offset < len(data):
    count = struct.unpack_from("<I", data, offset)[0] + 1
    header = (4 * (count + 1) + 7) & ~7
    end = offset + header + 8 * sum(struct.unpack_from(f"<{count}I", data, offset + 4))
    if count > 512 or end > len(data):
      raise ValueError("truncated or corrupt rlog")
    yield data[offset:end]
    offset = end


def split_rlog(path: str, out_dir: str) -> list[str] | None:
  """[rlog_1.zst, rlog_2.zst] 경로를 돌려준다. 30초 이하 세그먼트면 None.

  뒤 파일에도 initData와 carParams(50초 주기라 빠질 수 있음)를 앞에 붙여
  혼자서도 분석할 수 있게 한다.
  """
  first: list[bytes] = []
  second: list[bytes] = []
  headers: dict[str, bytes] = {}
  cut = None
  second_has_car_params = False

  for raw in _messages(_read(path)):
    with log.Event.from_bytes(raw) as event:
      mono = event.logMonoTime
      try:
        which = event.which()
      except Exception:
        which = None
    # initData의 시각은 주행 시작 시각이라 세그먼트 시작 기준으로 쓸 수 없다.
    if cut is None and which != "initData":
      cut = mono + SPLIT_SECONDS * 1_000_000_000
    if which in ("initData", "carParams"):
      headers.setdefault(which, raw)
    if cut is not None and mono >= cut:
      second.append(raw)
      second_has_car_params |= which == "carParams"
    else:
      first.append(raw)

  if not second:
    return None

  wanted = ["initData"] if second_has_car_params else ["initData", "carParams"]
  second[:0] = [headers[name] for name in wanted if name in headers]

  compressor = zstd.ZstdCompressor(level=COMPRESSION_LEVEL)
  paths = []
  for number, messages in enumerate((first, second), 1):
    out = os.path.join(out_dir, f"rlog_{number}.zst")
    with open(out, "wb") as f:
      f.write(compressor.compress(b"".join(messages)))
    paths.append(out)
  return paths
