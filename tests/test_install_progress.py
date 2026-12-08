"""Into a log (setup through ai-serve) the download shows a line every few seconds -- owner 2026-12-08: a line per
10 % left "1 / 9285 MB" standing for minutes in another plugin; Iris' model is ~5 GB."""
import hashlib
import io

from sd_plugin import install


class Resp(io.BytesIO):
    headers = {"Content-Length": str(40 << 20)}

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_a_line_every_few_seconds_into_a_log(tmp_path, monkeypatch, capsys):
    data = b"x" * (40 << 20)
    monkeypatch.setattr(install.urllib.request, "urlopen", lambda req, timeout=60: Resp(data))
    monkeypatch.setattr(install.sys.stdout, "isatty", lambda: False)
    clock = [0.0]

    def tick():
        clock[0] += 1.0                       # every 1 MB chunk takes a second
        return clock[0]
    monkeypatch.setattr(install.time, "monotonic", tick)
    install._download("http://x/model.gguf", tmp_path / "m.gguf", hashlib.sha256(data).hexdigest(), "Iris")
    lines = [l for l in capsys.readouterr().out.splitlines() if "/ 40 MB" in l]
    assert 8 <= len(lines) <= 20 and lines[-1].strip().startswith("Iris: 40 / 40 MB")
