# 世界のアドから Global Q格納(2026-12-14)
- fapi.py: Flow API(curl経由。トークンは get_flow_token.js をポート9232に変えて取得→tok.txt)。環境=Default-fccbe2bf-88de-49c4-af92-1e9500cb29a4
- clean_expr.py: 見出しタグ→pの置換式(HtmlToTextの大文字化回避)
- backfill.py / scrape.js: Teamsチャネル(9226)から投稿HTMLを取り、一時フロー経由でList1へ追い格納した手順(再利用時はパス要調整)
- main_def_backup_20261214.json: 修正前のフロー定義(旧)
- probe9.js: Global_info_tools.aspx のバージョン履歴から旧「世界のアドから」カードを探す(出力を5000字で切っているので、hit のみ出す形に直して再実行すること)
- canvas_info_tool_sanitary.html: サブページ(hero/説明/戻るボタン/本文/フッター)の骨格。新ページはこれを流用する。
