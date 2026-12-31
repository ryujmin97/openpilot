import asyncio

from openpilot.selfdrive.carrot import gdrive_upload


class _Resp:
  def __init__(self, status, data=None, headers=None):
    self.status = status
    self.headers = headers or {}
    self._data = data or {}

  async def json(self, content_type=None):
    return self._data

  async def __aenter__(self):
    return self

  async def __aexit__(self, *args):
    return False


class _Session:
  posts: list = []

  def __init__(self, *args, **kwargs):
    pass

  async def __aenter__(self):
    return self

  async def __aexit__(self, *args):
    return False

  def post(self, url, **kwargs):
    _Session.posts.append((url, kwargs))
    if kwargs.get("params", {}).get("uploadType") == "resumable":
      return _Resp(200, headers={"Location": "session-uri"})
    return _Resp(200, {"id": "sub", "webViewLink": "link"})

  def put(self, url, **kwargs):
    return _Resp(200, {"id": "file"})


def _patch(monkeypatch):
  async def token(session):
    return "t"

  async def root(session, tok):
    return "root"

  _Session.posts = []
  monkeypatch.setattr(gdrive_upload.aiohttp, "ClientSession", _Session)
  monkeypatch.setattr(gdrive_upload, "_get_access_token", token)
  monkeypatch.setattr(gdrive_upload, "_ensure_folder", root)


def test_create_upload_folder_is_inside_log_folder(monkeypatch):
  _patch(monkeypatch)
  result = asyncio.run(gdrive_upload.create_upload_folder("20270101_093000"))
  assert result["id"] == "sub"
  body = _Session.posts[0][1]["json"]
  assert body["name"] == "20270101_093000"
  assert body["parents"] == ["root"]


def test_upload_uses_given_folder_or_log_folder(monkeypatch, tmp_path):
  _patch(monkeypatch)
  path = tmp_path / "a.zip"
  path.write_bytes(b"x")
  asyncio.run(gdrive_upload.upload_file_resumable(str(path), "a.zip", folder_id="sub"))
  asyncio.run(gdrive_upload.upload_file_resumable(str(path), "a.zip"))
  assert [p[1]["json"]["parents"] for p in _Session.posts] == [["sub"], ["root"]]
