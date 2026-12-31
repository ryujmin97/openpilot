import queue
import threading
import time

from openpilot.system.ui.lib.application import GuiApplication


class SlowStdin:
  closed = False

  def __init__(self):
    self.written = []

  def write(self, data):
    time.sleep(0.02)
    self.written.append(data)

  def flush(self):
    pass

  def close(self):
    self.closed = True


class FakeProc:
  def __init__(self):
    self.stdin = SlowStdin()

  def wait(self, timeout=None):
    return 0


def test_close_writes_every_queued_frame():
  app = GuiApplication.__new__(GuiApplication)
  proc = FakeProc()
  frames = queue.Queue(maxsize=8)
  for i in range(8):
    frames.put_nowait(bytes([i]))
  stop_event = threading.Event()
  thread = threading.Thread(target=app._ffmpeg_writer_thread, args=(frames, stop_event, proc), daemon=True)
  app._ffmpeg_proc, app._ffmpeg_queue, app._ffmpeg_stop_event, app._ffmpeg_thread = proc, frames, stop_event, thread
  thread.start()

  app.close_ffmpeg()

  assert proc.stdin.written == [bytes([i]) for i in range(8)]
  assert proc.stdin.closed
  assert not thread.is_alive()
  assert app._ffmpeg_queue is None
