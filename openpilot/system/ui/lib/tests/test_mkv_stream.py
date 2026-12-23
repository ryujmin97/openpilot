import shutil
import subprocess

import pytest

from openpilot.system.ui.lib.mkv_stream import mkv_frame_prefix, mkv_header


@pytest.mark.skipif(shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None, reason="ffmpeg not available")
def test_ffmpeg_keeps_capture_timestamps(tmp_path):
  width, height = 64, 32
  frame = bytes(width * height * 4)
  timestamps = [0, 150, 300, 1400, 1550, 4000]  # uneven capture intervals
  stream = mkv_header(width, height) + b"".join(mkv_frame_prefix(t, len(frame)) + frame for t in timestamps)

  out = tmp_path / "out.mkv"
  subprocess.run(["ffmpeg", "-v", "error", "-f", "matroska", "-i", "pipe:0", "-fps_mode", "passthrough",
                  "-c:v", "rawvideo", str(out)], input=stream, check=True)
  probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "packet=pts_time", "-of", "csv=p=0", str(out)],
                         capture_output=True, text=True, check=True)
  assert [round(float(x.strip(",")) * 1000) for x in probe.stdout.split()] == timestamps
