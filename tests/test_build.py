"""サイトがエラーなくビルドできるかを確認する。"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(settings: str, output: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pelican",
            "content",
            "-s",
            settings,
            "-o",
            str(output),
            "--fatal",
            "warnings",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


def test_dev_build(tmp_path: Path) -> None:
    result = build("pelicanconf.py", tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "index.html").exists()
    assert (tmp_path / "posts" / "first-post" / "index.html").exists()
    assert (tmp_path / "about" / "index.html").exists()
    assert (tmp_path / "category" / "news" / "index.html").exists()
    article = (tmp_path / "posts" / "first-post" / "index.html").read_text(
        encoding="utf-8"
    )
    assert "ozhi-rase" not in article


def test_publish_build(tmp_path: Path) -> None:
    result = build("publishconf.py", tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "index.html").exists()
    assert (tmp_path / "feeds" / "all.atom.xml").exists()
    assert (tmp_path / "feeds" / "news.atom.xml").exists()
    index = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert "https://hira5201.github.io/fuzzy-chainsaw/" in index
