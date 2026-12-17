---
name: feedback-gmail-for-personal-clients
description: 蒼炎動画の齋藤さんなど個人案件のやり取りは会社メールでなく個人Gmail(maxakisan@gmail.com)に来る。メール確認は最初にGmail(9227)も見る
metadata:
  type: feedback
---

個人案件(齋藤友紀さん蒼炎動画など)のFBは個人Gmailに届く。会社メール(OutlookExport)には出ない。2026-11-03に会社メールだけ探して「見つからない」と答え、指摘された。

**How to apply:** 個人案件のFB・連絡を探すときは、先に個人Gmailを見る。個人Macの9227(timetree-bot)が止まっていたら `Google Chrome --remote-debugging-port=9227 --user-data-dir=~/.chrome-profiles/timetree-bot --window-position=-2500,-2500` で起動し、Python playwright(`connect_over_cdp`)でGmail検索URLを開く。使ったタブは閉じる。会社メール同期が止まったら `cd ~/OutlookExport && python3 sync_power_automate_export.py` を手動実行。関連: [[browser-account-routing]]

**2026-11-03 更新:** ブラウザではなくIMAP CLIを使う: `python3 ~/ICPTokyo2022 Dropbox/中村正樹/.claude-sync/Scripts/gmail_cli/gmail_cli.py search|read|recent`(アプリパスワードはキーチェーン gmail-imap-app)。詳細は同フォルダ README.md。ブラウザ(9227)は最後の手段。

**2026-11-17 更新:** gmail_cli に `draft`(返信下書き作成、--reply-uid)と `attach`(添付保存)を追加。Gmailの閲覧・返信下書きはブラウザでなく必ずこのCLI。ブラウザで読んでいて指摘された(トークン消費)。会社Macは11/4登録済み。
