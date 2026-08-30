# 実装ステップ

1つずつ進める。各ステップ完了後に自分で実行して、コードを読んでから次へ。
ステップ5まではAPIキー不要・完全無料。ここまでで実用性の8割が出る。

## Step 1: RSS 1本を取る

- [x] `uv init` / `uv add feedparser`
- [x] Qiitaのフィードを1本取ってタイトルとURLをprintするだけ
- [x] 学ぶこと: uvの使い方、ライブラリのimport、for文、辞書アクセス

## Step 2: 複数ソースをYAMLから読む

- [x] `uv add pyyaml`
- [x] `config/sources.yaml` にカテゴリ別にURLを列挙
- [x] 全部取得して1つのリストにまとめる
- [x] `models.py` に共通の記事スキーマを定義（title / url / published / source / category）
- [x] 学ぶこと: 設定の外出し、dataclass、リスト操作

## Step 3: 期間で絞る

- [ ] 直近24時間（月曜は72時間）の記事だけ残す
- [ ] タイムゾーンをJSTに揃える
- [ ] 学ぶこと: datetime。ここは必ずハマるので独立させてある

## Step 4: 関心事で絞る

- [ ] `config/interests.yaml` を作る（high / mid / low / exclude）
- [ ] キーワード一致でスコアを付ける
- [ ] `exclude` に当たるものを落とす
- [ ] `data/seen.json` に送信済みURLを記録して重複を除く
- [ ] 学ぶこと: 条件分岐、集合、JSONの読み書き

## Step 5: Markdownに整形して保存

- [ ] カテゴリ別に並べて `out/briefs/YYYY-MM-DD.md` に出力
- [ ] ここで一度、毎朝手動実行して1週間運用してみる
- [ ] 1週間分の結果を見て `interests.yaml` を調整する

## Step 6: LLMで要約と優先度付け

- [ ] Anthropic APIキーを `.env` に置く
- [ ] 記事タイトルと概要を渡して、要約と「今日の3行」を生成
- [ ] 5000文字に収まらない場合は要約を短くする
- [ ] 学ぶこと: APIリクエスト、環境変数、エラーハンドリング

## Step 7: 指数を足す

- [ ] Stooqから日経平均・ドル円を取得して1行だけ添える
- [ ] 取得失敗時はその行を省略する（全体は落とさない）

## Step 8: LINE送信

- [ ] 通知専用のLINE公式アカウントを新規作成
- [ ] Messaging APIを有効化してチャネル情報を取得
- [ ] `.env` にトークンを置いて自分宛にプッシュ送信
- [ ] 月200通の無料枠。1日1通なら月31通

## Step 9: 定期実行

- [ ] macOSならlaunchd、Linuxならcron、常時起動しないならGitHub Actions
- [ ] 毎朝8:30
- [ ] 失敗時に気づける仕組みを最低限入れる

## 後回しにするもの

- お得情報・ポイント経済圏（公式RSSがないためGrok経由になる）
- LINEからの返信受信（Webhookサーバーが必要）
- 記事の全文取得
