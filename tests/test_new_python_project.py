"""tools/new_python_project.py のテスト。"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from new_python_project import create_project, to_package_name  # noqa: E402


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("my-tool", "my_tool"),
        ("Hello World", "hello_world"),
        ("2026app", "app_2026app"),
    ],
)
def test_to_package_name(name: str, expected: str) -> None:
    assert to_package_name(name) == expected


def test_created_project_passes_its_own_tests(tmp_path: Path) -> None:
    target = tmp_path / "my-tool"
    create_project(target)
    assert (target / "src/my_tool/main.py").exists()
    # できたひな形のテストがそのまま通ることを確かめる
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"], cwd=target, capture_output=True
    )
    assert result.returncode == 0, result.stdout.decode()


def test_refuses_non_empty_folder(tmp_path: Path) -> None:
    (tmp_path / "x.txt").write_text("既存", encoding="utf-8")
    with pytest.raises(FileExistsError):
        create_project(tmp_path)
