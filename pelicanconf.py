"""開発用の Pelican 設定。

`pelican --autoreload --listen` や `pelican content` で使われる。
"""

AUTHOR = "hira5201"
SITENAME = "hira5201 のブログ"
SITEURL = ""  # 開発中は空のままでよい

PATH = "content"
ARTICLE_PATHS = ["posts"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["images"]

TIMEZONE = "Asia/Tokyo"
DEFAULT_LANG = "ja"
DEFAULT_DATE_FORMAT = "%Y年%m月%d日"

# URL は記事の Slug から作る（例: /posts/first-post/）
ARTICLE_URL = "posts/{slug}/"
ARTICLE_SAVE_AS = "posts/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

DEFAULT_PAGINATION = 10

# カテゴリーの URL に使う英語の名前（plugins/category_slugs.py が使う）
# 新しいカテゴリーを作ったら、ここにも追加する
CATEGORY_SLUGS = {
    "お知らせ": "news",
}
CATEGORY_URL = "category/{slug}/"
CATEGORY_SAVE_AS = "category/{slug}/index.html"

PLUGIN_PATHS = ["plugins"]
PLUGINS = ["category_slugs"]

# 開発中はフィードを作らない
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# ローカルでファイルを直接開いてもリンクが切れないようにする
RELATIVE_URLS = True
