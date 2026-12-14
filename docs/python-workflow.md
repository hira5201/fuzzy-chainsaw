# Python プログラム作成の手順書

Claude Code に Python のプログラム作成を頼んだとき、実際に行っている作業の流れをまとめたものです。
自分で作るときのチェックリストとしても使えます。

## 0. ひな形を作る（自動化済み）

```bash
python tools/new_python_project.py ../my-tool        # フォルダとひな形を作る
python tools/new_python_project.py ../my-tool --venv # 仮想環境も作り、ruff と pytest を入れる
```

できあがる構成:

```
my-tool/
├── src/my_tool/__init__.py
├── src/my_tool/main.py    # 本体（main 関数から始まる）
├── tests/test_main.py     # pytest のテスト
├── pyproject.toml         # ruff・pytest の設定
├── requirements.txt       # 依存パッケージ
├── README.md
└── .gitignore
```

## 1. 要件を確かめる

- 何を入力して、何が出力されれば完成か（完成の条件）を 1〜2 行で書き出す
- 分からない点は作り始める前に決める（後から直すほど手間が増える）

## 2. 設計する

- 処理を「入力を読む → 計算する → 出力する」のように小さな関数に分ける
- 計算部分は画面表示やファイル操作から切り離す（テストしやすくなる）
- 設定値（ファイル名・上限値など）は定数（`UPPER_SNAKE_CASE`）にまとめる

## 3. 実装する

- 関数には型ヒント（引数や戻り値の型の注釈）を付ける
- 1 つの関数は 1 つの仕事だけにする
- エラーになりそうな所（ファイルがない、数字でない入力など）は先に確認する

## 4. テストを書く

- `tests/` に `test_〇〇.py` を作り、正常な例と異常な例を 1 つずつ以上書く
- 不具合を直したら、その不具合を再現するテストも足す

## 5. チェックする（毎回この順番で）

```bash
ruff format .     # 見た目を自動で整える
ruff check . --fix  # 書き方の問題を見つけて、直せるものは直す
pytest            # テストを実行する
python -m my_tool.main  # 実際に動かして確かめる（src/ に入って実行するか、PYTHONPATH=src を付ける）
```

すべて通るまで 3〜5 を繰り返す。

## 6. 仕上げる

- README に「何をするか」「使い方」を書く
- 依存パッケージを足したら `requirements.txt` に反映する
- Git でコミットする（1 行目に何をしたかを簡潔に）
