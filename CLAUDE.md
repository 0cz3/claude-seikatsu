# seikatsu-kit

生活まわりの情報収集を自動化するツール群。
共通基盤を `core/` に置き、個別ツールを `tools/` に並べる。

現在のツール:
- `morning` — 毎朝8:30に関心事に沿った情報ダイジェストをLINEへ送る

将来追加予定:
- `trip` — 旅行の宿・食事・観光の候補収集

## 絶対ルール

- 取得はRSSと公式APIのみ。スクレイピングはしない
- 取得元に書かれていない内容を推測で書かない
- すべての項目に取得元URLと取得日時を併記する
- 秘密情報は `.env` にのみ置く。コードにベタ書きしない
- 個人設定は `config/` にのみ置く。`src/` には一切書かない
- 取得したデータは `data/` と `out/` にのみ書く
- 各ステップで、ロジックの純粋な部分をテストする
- テストは通信・ファイル読み書きをしない。固定データを tests/fixtures/ に置いて使う
- テストを書けない形になっていたら、テストできる形に分けてから実装する
- ステップ完了の条件は「動くこと」ではなく「uv run pytest が通ること」

## 実装の進め方

- `TODO.md` のステップを1つずつ実装する。まとめて進めない
- 実装前に、変更・作成するファイルを宣言する
- 指示していないファイル・ディレクトリを勝手に作らない
- 各ステップ完了時点で必ず動く状態にする
- DBサーバーは使わない。保存はJSONとMarkdownのみ
- Web UI、認証、Dockerは作らない
- 抽象化は2回目の実例が出てから行う。先回りして共通化しない

## 技術方針

- パッケージ管理は uv のみ。pip / venv / conda の手順は使わない
- 依存は必要になった時点で `uv add` する
- 標準ライブラリで足りるものはライブラリを足さない
- 型ヒントを書く
- 1ファイル150行を超えたら分割を検討する

## core と tools の切り分け

`core/` に置くのは「2つ目のツールでも確実に使う」ものだけ。
判断に迷うものは `tools/` 側に置く。実際に2つ目で必要になった時点で
`core/` へ移す。

- core: HTTP取得、設定読み込み、共通スキーマ、既読管理・名寄せ、
  Markdown整形、LINE送信
- tools: 各ツール固有の取得元、絞り込みロジック、出力の組み立て

## ディレクトリ

```
seikatsu-kit/
├── CLAUDE.md
├── TODO.md
├── pyproject.toml
├── .env                        # gitignore
├── .env.example
├── config/
│   ├── interests.yaml          # gitignore
│   ├── interests.example.yaml
│   ├── sources.yaml            # gitignore
│   ├── sources.example.yaml
│   ├── profile.yaml            # gitignore
│   └── profile.example.yaml
├── src/seikatsu/
│   ├── cli.py
│   ├── core/
│   │   ├── models.py
│   │   ├── config.py
│   │   ├── fetch.py
│   │   ├── dedup.py
│   │   ├── render.py
│   │   └── notify.py
│   └── tools/
│       └── morning/
│           ├── sources/
│           ├── filter.py
│           └── run.py
├── data/                       # gitignore
└── out/                        # gitignore
```

## コマンド

```
uv run sk morning --dry     # 取得して表示するだけ
uv run sk morning           # 取得して out/briefs/ に保存
uv run sk morning --send    # 保存してLINEへ送信
```

## morning の出力仕様

LINEのテキストメッセージは1通5000文字が上限。
超える場合は要約を短くして1通に収める。分割送信はしない。

```
■ 2026/08/30(土) 朝のブリーフ

【今日の3行】
・...

【AI/開発】
1. 要約を1〜2文で
   https://...

【福岡】
2. ...

【経済・制度】
3. ...

日経平均 12,345円 (前日比 +123)  ドル円 150.12
```

送信内容と同じものを必ず `out/briefs/YYYY-MM-DD.md` にも保存する。
深掘りはこのファイルをClaude Codeで開いて行う。

- 応答・計画・コミットメッセージは日本語で書く
- コード内の識別子とファイル名は英語。コメントとdocstringは日本語
- bashコマンドのdescription