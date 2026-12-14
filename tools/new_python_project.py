"""Python プログラムのひな形（フォルダ・設定・テスト）を作るスクリプト。

使い方:
    python tools/new_python_project.py 作りたいフォルダ [--venv]
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

# ひな形に入れる依存パッケージ（バージョン固定）
DEV_REQUIREMENTS = "ruff==0.17.7\npytest==9.2.0\n"

PYPROJECT = """[project]
name = "{name}"
version = "0.1.0"
requires-python = ">=3.12"

[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
"""

MAIN_PY = '''"""{name} の本体。"""


def greet(name: str) -> str:
    """あいさつの文字列を返す。"""
    return f"こんにちは、{{name}}さん"


def main() -> None:
    """プログラムの入口。"""
    print(greet("世界"))


if __name__ == "__main__":
    main()
'''

TEST_PY = """from {package}.main import greet


def test_greet() -> None:
    assert greet("太郎") == "こんにちは、太郎さん"
"""

README = """# {name}

## 使い方

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m {package}.main
```

## チェック

```bash
ruff format .
ruff check . --fix
pytest
```
"""

GITIGNORE = ".venv/\n__pycache__/\n.pytest_cache/\n.ruff_cache/\n"


def to_package_name(name: str) -> str:
    """フォルダ名を Python のパッケージ名（英小文字と _ だけ）に変換する。"""
    package = re.sub(r"[^0-9a-z_]", "_", name.lower()).strip("_")
    if not package or package[0].isdigit():
        package = f"app_{package}".rstrip("_")
    return package


def build_files(name: str) -> dict[str, str]:
    """作成するファイルのパスと中身の対応表を返す。"""
    package = to_package_name(name)
    return {
        "pyproject.toml": PYPROJECT.format(name=name),
        "requirements.txt": DEV_REQUIREMENTS,
        "README.md": README.format(name=name, package=package),
        ".gitignore": GITIGNORE,
        f"src/{package}/__init__.py": "",
        f"src/{package}/main.py": MAIN_PY.format(name=name),
        "tests/test_main.py": TEST_PY.format(package=package),
    }


def create_project(target: Path) -> list[Path]:
    """ひな形を作り、作ったファイルの一覧を返す。既にあるフォルダには作らない。"""
    if target.exists() and any(target.iterdir()):
        raise FileExistsError(f"{target} は空ではありません")
    created = []
    for relative, content in build_files(target.resolve().name).items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        created.append(path)
    return created


def create_venv(target: Path) -> None:
    """仮想環境を作り、requirements.txt のパッケージを入れる。"""
    venv = target / ".venv"
    subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
    bin_dir = "Scripts" if sys.platform == "win32" else "bin"
    pip = venv / bin_dir / "pip"
    requirements = target / "requirements.txt"
    subprocess.run([str(pip), "install", "-r", str(requirements)], check=True)


def main() -> None:
    """コマンドラインの入口。"""
    parser = argparse.ArgumentParser(description="Python プログラムのひな形を作る")
    parser.add_argument("target", type=Path, help="作成するフォルダ")
    parser.add_argument(
        "--venv", action="store_true", help="仮想環境を作り依存パッケージを入れる"
    )
    args = parser.parse_args()

    for path in create_project(args.target):
        print(f"作成: {path}")
    if args.venv:
        create_venv(args.target)
    print("完了。手順は docs/python-workflow.md を参照してください。")


if __name__ == "__main__":
    main()
