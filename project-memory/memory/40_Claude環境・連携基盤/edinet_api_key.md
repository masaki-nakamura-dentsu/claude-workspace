---
name: edinet-api-key
description: EDINET API v2のキーの保存場所と発行時のハマりどころ(ログイン後の白画面、確認ダイアログの自動消去)
metadata:
  type: reference
---
- 発行日: 2026-10-29。キーは `~/.config/edinet/api_key`(会社Mac、chmod 600)。記録・資料には書かない。無期限、再発行は発行画面の「APIキー再発行」のみ。
- 白画面の正体: `api.edinet-fsa.go.jp/api/auth/index.aspx?mode=1` は発行画面をポップアップで開くだけの中継ページ(白が正常)。発行画面は `https://api.edinet-fsa.go.jp/WEEE0090.aspx` を直接開く。`mode=2` は削除用なので開かない(セッションが削除画面になる)。
- 「Saveで一瞬表示されて消える」= CDPに接続中のPlaywrightがconfirmダイアログを自動で閉じていた。dialogハンドラ(accept)を付ける、または接続中のスクリプトを止める。[[shared-bot-browser]]
- 使い方: `https://api.edinet-fsa.go.jp/api/v2/documents.json?date=YYYY-MM-DD&type=2&Subscription-Key=<key>`
