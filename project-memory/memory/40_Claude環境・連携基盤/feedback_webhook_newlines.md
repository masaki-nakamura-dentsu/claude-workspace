---
name: feedback-webhook-newlines
description: Teams Webhook通知の本文は改行して読みやすく送る(実際の改行コードで表示OK確認済み)
metadata:
  type: feedback
---

Teams Webhook通知(全スクリプト・対話セッション共通)は、本文を項目ごとに改行して送る。

**Why**: 2026-11-04、以前の送信口が本文を「 / 」区切りの1行に潰していて読みにくいと指摘された。試験通知で`\n`方式・`<br>`方式ともに改行表示されると確認。過去の「改行でPAが失敗する」は生の改行を手組みJSONに入れていたのが原因。

**How to apply**: 送信口 `.claude-sync/Scripts/notify/teams_notify.{py,sh,js}` を使えば自動で改行される。`send_teams`(~/.zshenv)も改行入り対応済み(バックアップ ~/.zshenv.bak_20261104)。件名は28字以内・1行のまま。関連: [[teams_webhook_powerautomate]]。
