# CLAUDE.md

このファイルは、このリポジトリで作業する Claude Code 向けの指示書です。
毎回のセッション開始時に読み込まれるので、ここに書いてあることは改めてユーザーに質問しないでください。

## プロジェクト概要

- **内容:** 個人ブログのソースコード
- **リポジトリ:** `hira5201/fuzzy-chainsaw`（Public。GitHub Pages を無料で使うため公開にした）
- **公開 URL:** https://hira5201.github.io/fuzzy-chainsaw/
- **言語:** Python
- **状態:** Pelican の初期設定済み。サンプル記事 1 件と About ページ 1 件がある。

## 方針（決定済み）

| 項目 | 決定内容 |
| --- | --- |
| 仕組み | 静的サイトジェネレーター **Pelican** を使う。記事は Markdown で書き、HTML を生成する |
| 公開先 | **GitHub Pages**（GitHub Actions で自動公開。独自ドメインは未使用） |
| 言語 | Claude の返答・コードコメント・コミットメッセージはすべて **日本語** |
| ユーザーの経験 | プログラミング経験は「少しある」程度。要点を押さえて説明し、専門用語には一言補足を付ける |

方針を変える提案は歓迎しますが、変える前に必ずユーザーに確認してください。

## ディレクトリ構成

```
fuzzy-chainsaw/
├── .github/workflows/
│   └── deploy.yml      # チェック → ビルド → GitHub Pages への公開
├── content/            # 記事（Markdown）
│   ├── posts/          # ブログ記事
│   ├── pages/          # 固定ページ（About など）
│   └── images/         # 記事で使う画像
├── themes/             # 自作テーマ（必要になったら作る。今は Pelican 標準テーマ）
├── plugins/            # 自作プラグイン
│   └── category_slugs.py  # カテゴリーの URL を英語にする
├── tests/              # pytest のテスト（記事の規約チェック・ビルド確認）
├── output/             # 生成された HTML（.gitignore 対象・コミットしない）
├── pelicanconf.py      # 開発用設定
├── publishconf.py      # 公開用設定
├── requirements.txt    # 依存パッケージ（バージョン固定）
├── pyproject.toml      # ruff・pytest の設定
└── CLAUDE.md
```

## セットアップ・ビルド・テストコマンド

Python 3.12 以上（動作確認は 3.13）。仮想環境は `.venv/`（`.gitignore` 済み）。

```bash
# 初回セットアップ
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 開発サーバー（記事を保存すると自動で再生成。http://localhost:8000）
pelican --autoreload --listen

# 開発用ビルド
pelican content -s pelicanconf.py

# 公開用ビルド
pelican content -s publishconf.py

# フォーマット・Lint
ruff format .
ruff check . --fix

# テスト
pytest
```

`requirements.txt` は `pelican[markdown]`・`ruff`・`pytest` をバージョン固定で記載している。
パッケージを追加・更新したら `requirements.txt` にも反映する。

テストの中身:
- `tests/test_content.py`: 記事のファイル名・必須メタデータ・Slug・カテゴリーの英語 URL の規約チェック
- `tests/test_build.py`: 開発用・公開用の両設定で、警告なしでビルドできるか

作業を終える前に `ruff format .`・`ruff check .`・`pytest`・`pelican content` がすべて通ることを確認する。

## コーディング規約

### Python
- PEP 8 に従い、フォーマットとチェックは **ruff** に任せる（行の長さは 88 文字）
- 命名規則:
  - 変数・関数・モジュール: `snake_case`
  - クラス: `PascalCase`
  - 定数・Pelican の設定値: `UPPER_SNAKE_CASE`（例: `SITENAME`, `TIMEZONE`）
- 関数には型ヒントを付ける
- コメントと docstring は日本語で書く
- 設定値は `pelicanconf.py` / `publishconf.py` に集め、コード内に直接書かない

### 記事（Markdown）
- ファイル名は `YYYY-MM-DD-英小文字のスラッグ.md`（例: `2026-12-11-first-post.md`）
- 先頭にメタデータを書く:
  ```markdown
  Title: 記事タイトル
  Date: 2026-12-11 10:00
  Category: 日記
  Tags: python, ブログ
  Slug: first-post
  Summary: 一覧に表示する短い要約
  ```
- タイムゾーンは `Asia/Tokyo`、サイトの言語は `ja`
- 画像は `content/images/` に置き、`{static}/images/ファイル名` で参照する
- カテゴリー名は日本語でよい。ただし新しいカテゴリーを使うときは、`pelicanconf.py` の
  `CATEGORY_SLUGS` に英語の URL（例: `"日記": "diary"`）を追加する（ないとテストが失敗する）

## 公開（デプロイ）

- `main` ブランチにプッシュすると、GitHub Actions（`.github/workflows/deploy.yml`）が自動で動く
  1. `ruff format --check .` と `ruff check .`
  2. `pytest`
  3. `pelican content -s publishconf.py`
  4. `output/` を GitHub Pages に公開
- チェックやテストが 1 つでも失敗すると公開されない。プッシュ前に手元で同じチェックを通す
- 実行結果はリポジトリの「Actions」タブで確認できる
- 公開 URL を変える場合（独自ドメインなど）は `publishconf.py` の `SITEURL` と
  `tests/test_build.py` の URL の確認を合わせて直す

## Git の運用

- デフォルトブランチは `main`
- コミットやプッシュは、ユーザーに頼まれたときだけ行う
- コミットメッセージは日本語で、何をしたかを 1 行目に簡潔に書く（例: `記事「はじめての投稿」を追加`）
- `output/`、`.venv/`、`__pycache__/` などの生成物はコミットしない

## 注意事項

- ユーザーの記事の文章を勝手に書き換えない。誤字などの修正は提案にとどめ、了承を得てから直す
- 個人ブログなので、メールアドレスなどの個人情報を設定ファイルや記事に勝手に書き込まない
- リポジトリは Public なので、パスワード・API キー・未公開にしたい下書きなどをコミットしない
  （下書きは記事のメタデータに `Status: draft` を付けると、公開されない）
