---
name: project_people_db_koyu_kankei
description: 交友関係情報(人ごとフォルダ)と録音の文字起こし→日記の運用ルール
metadata:
  type: project
---
- 場所: `Dropbox/中村正樹/交友関係情報/<姓 名>/`(プロフィール.md・自動集計_日付.md・メール/録音・会話/写真/その他)。録音全文は `_録音/<日付_予定名>/文字起こし_*.md`。
- 追加スクリプト: `.claude-sync/Scripts/people_db/build_person.py "姓 名" email…`(Outlookメール・予定から集計、プロフィールは上書きしない)。
- 録音の流れ: Word for the web(会社ブラウザ)の「トランスクリプト」で書き起こし(話者分離)→会社Difyで要約→Obsidian日記(memory/Daily/YYYY/MM/日付.md の「## 日記」)。人物は Outlook予定の出席者で特定。
- 本人指示(2026-12-04): メール・チャット・録音などすべてから「誰々はこういう人」を人ごとに蓄積していく。
**Why:** 交友関係を一人ずつ把握・活用したい。**How to apply:** 新しい録音・メール整理のたびに該当者の プロフィール.md の接点ログを更新する。話者の人物特定は推定と明記する。
関連: [[20261204_recordings_word_transcribe_people_db]]
