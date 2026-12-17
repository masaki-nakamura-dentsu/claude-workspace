---
name: feedback_email_drafts_plain_text
description: メール下書きは基本プレーンテキストで作る(HTML書式にしない)
metadata:
  type: feedback
---
Outlook等でメール下書きを作るときは、基本プレーンテキスト形式で作成する。
**Why:** 2026-11-17 Smart-KINMUの太田さん宛下書きをHTML本文で作ったところ、プレーンテキストにするよう指示された。
**How to apply:** `_receive_and_process.py` の `create_outlook_draft_with_attachment` は `_body_to_html` でHTML本文にしている。今後の下書き作成ではAppleScriptで plain text 指定にするか、スクリプト側を修正して使う。元メールがあるときは返信として作れるか先に探す。
