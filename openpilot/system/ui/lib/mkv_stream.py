"""Minimal Matroska wrapper for piping raw RGBA frames to ffmpeg with capture timestamps."""


def _element(element_id: str, payload: bytes) -> bytes:
  return bytes.fromhex(element_id) + b"\x01" + len(payload).to_bytes(7, "big") + payload


def _uint(element_id: str, value: int) -> bytes:
  return _element(element_id, value.to_bytes(8, "big"))


def mkv_header(width: int, height: int) -> bytes:
  ebml = _element("1a45dfa3", _element("4282", b"matroska") + _uint("4287", 4) + _uint("4285", 2))
  segment_start = bytes.fromhex("18538067") + b"\x01" + b"\xff" * 7  # unknown size, streamed
  info = _element("1549a966", _uint("2ad7b1", 1_000_000))  # timestamps in milliseconds
  video = _element("e0", _uint("b0", width) + _uint("ba", height) + _element("2eb524", b"RGBA"))
  track = _element("ae", _uint("d7", 1) + _uint("73c5", 1) + _uint("83", 1) + _element("86", b"V_UNCOMPRESSED") + video)
  return ebml + segment_start + info + _element("1654ae6b", track)


def mkv_frame_prefix(timestamp_ms: int, frame_size: int) -> bytes:
  """Bytes to write right before one frame: one cluster holding one keyframe block."""
  timestamp = _uint("e7", timestamp_ms)
  block_head = b"\x81\x00\x00\x80"  # track 1, relative time 0, keyframe
  block = b"\xa3\x01" + (len(block_head) + frame_size).to_bytes(7, "big") + block_head
  cluster_size = len(timestamp) + len(block) + frame_size
  return bytes.fromhex("1f43b675") + b"\x01" + cluster_size.to_bytes(7, "big") + timestamp + block
