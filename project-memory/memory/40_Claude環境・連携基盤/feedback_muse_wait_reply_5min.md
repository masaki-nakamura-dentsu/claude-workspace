---
name: feedback-muse-wait-reply-5min
description: ペト(muse.ai)へ送信したら、約5分は返信を待ってから報告する(待たずに終わらない)
metadata:
  type: feedback
---
ペトにメッセージを送ったあとは、約5分間は返信を待つ(muse_watch.js をMonitorで起動、または muse_lib.js で数十秒おきに確認)。返信を読んでから、ユーザーに結果を報告する。

**Why:** 2026-11-05 ユーザー指示。送信直後に「返信は未確認」で終えたところ、実際にはペトがすぐ返信していた。
**How to apply:** `muse_send.js` 実行後、最長5分は返信待ち。来たら内容を要約して報告。5分来なければ「未返信」と報告し、以降はMonitorで監視。関連: [[muse_ai_boss_channel]] [[feedback_muse_peto_not_obey_all]]
