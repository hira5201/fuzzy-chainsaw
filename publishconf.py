"""公開用の Pelican 設定。

`pelican content -s publishconf.py` で使う。開発用設定を読み込んでから上書きする。
"""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402, F403

# GitHub Pages の公開 URL
SITEURL = "https://hira5201.github.io/fuzzy-chainsaw"
RELATIVE_URLS = False

# フィード（RSS/Atom）
FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

# 古いファイルが残らないよう、ビルド前に output/ を空にする
DELETE_OUTPUT_DIRECTORY = True
