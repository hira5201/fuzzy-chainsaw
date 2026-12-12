"""カテゴリーの URL（スラッグ）を、設定した英語の名前にするプラグイン。

Pelican は日本語のカテゴリー名をローマ字風に変換して URL にする
（例: 「お知らせ」→ `ozhi-rase`）。読みにくいので、
`pelicanconf.py` の `CATEGORY_SLUGS` で決めた英語の名前を使う。
"""

from pelican import signals


def set_category_slug(content: object) -> None:
    """記事のカテゴリーに、CATEGORY_SLUGS で決めたスラッグを設定する。"""
    category = getattr(content, "category", None)
    if category is None:  # 固定ページなどカテゴリーがないもの
        return
    slugs: dict[str, str] = content.settings.get("CATEGORY_SLUGS", {})
    if category.name in slugs:
        category.slug = slugs[category.name]


def register() -> None:
    signals.content_object_init.connect(set_category_slug)
