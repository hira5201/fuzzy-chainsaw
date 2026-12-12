"""公開用の Pelican 設定。

`pelican content -s publishconf.py` で使う。開発用設定を読み込んでから上書きする。
"""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402, F403

# TODO: 公開先が決まったら公開 URL を設定する（例: "https://hira5201.github.io/fuzzy-chainsaw"）
SITEURL = ""
RELATIVE_URLS = False

# フィード（RSS/Atom）は公開 URL がないと正しく作れない。
# そのため SITEURL を設定したときだけ作る
if SITEURL:
    FEED_ALL_ATOM = "feeds/all.atom.xml"
    CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

# 古いファイルが残らないよう、ビルド前に output/ を空にする
DELETE_OUTPUT_DIRECTORY = True
