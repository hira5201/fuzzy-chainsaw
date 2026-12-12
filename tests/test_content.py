"""記事ファイルが CLAUDE.md の規約どおりに書かれているかを確認する。"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pelicanconf import CATEGORY_SLUGS  # noqa: E402

POSTS_DIR = Path(__file__).resolve().parent.parent / "content" / "posts"
FILENAME_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md$")
REQUIRED_METADATA = ["Title", "Date", "Category", "Slug", "Summary"]


def read_metadata(path: Path) -> dict[str, str]:
    """記事の先頭にある `キー: 値` の行を辞書にして返す。"""
    metadata: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            break  # 最初の空行でメタデータは終わり
        key, _, value = line.partition(":")
        metadata[key.strip()] = value.strip()
    return metadata


def post_files() -> list[Path]:
    return sorted(POSTS_DIR.glob("*.md"))


def test_posts_exist() -> None:
    assert post_files(), "content/posts/ に記事がありません"


def test_post_filenames() -> None:
    for path in post_files():
        assert FILENAME_PATTERN.match(path.name), (
            f"{path.name}: ファイル名は YYYY-MM-DD-スラッグ.md にしてください"
        )


def test_post_metadata() -> None:
    for path in post_files():
        metadata = read_metadata(path)
        for key in REQUIRED_METADATA:
            assert metadata.get(key), f"{path.name}: {key} がありません"


def test_slug_matches_filename() -> None:
    for path in post_files():
        slug = read_metadata(path)["Slug"]
        assert path.stem[11:] == slug, f"{path.name}: Slug とファイル名が違います"


def test_slugs_are_unique() -> None:
    slugs = [read_metadata(path)["Slug"] for path in post_files()]
    assert len(slugs) == len(set(slugs)), "同じ Slug の記事があります"


def test_categories_have_english_slug() -> None:
    for path in post_files():
        category = read_metadata(path)["Category"]
        assert category in CATEGORY_SLUGS, (
            f"{path.name}: カテゴリー「{category}」の英語の URL を "
            "pelicanconf.py の CATEGORY_SLUGS に追加してください"
        )
