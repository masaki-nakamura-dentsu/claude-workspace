---
name: project_word_auto_transcribe
description: 録音(m4a等)の書き起こしは頼まれたらWord for the webのトランスクリプトで自動実行(話者分離つき)。スクリプトと手順
metadata:
  type: feedback
---
本人指示(2026-12-04): 音声の書き起こしは、Wordの機能で自動的にやること(都度確認しない)。
- 実行: `.claude-sync/Scripts/word_transcribe/word_transcribe.sh <音声> <out.json> [port]`(会社Mac=9226, 個人Mac=9231=d.co.jp)。50MB超は自動でafconvert圧縮。話者付きJSON(time/spk/text)が出る。
- 手順: Word for the web(word.cloud.microsoft)→白紙文書→ホーム→ディクテーション▼→トランスクリプト→音声をアップロード。月上限30000分で実質無制限。完了まで音声長の1/10〜1/20程度。
- その後: `交友関係情報/_録音/<日付_予定名>/文字起こし_日付.md` に保存→長い録音は約9000字ずつ分割して会社Difyで詳細要約→Obsidian日記へ。話者の人物は Outlook予定の出席者から推定(推定と明記)。
**Why:** 録音を日記・人物情報に自動で取り込みたい。**How to apply:** 録音が渡されたら、まず上記を実行。要約は簡略にせず内容を網羅する(2026-12-04の指摘)。
関連: [[project_people_db_koyu_kankei]] [[browser_account_routing]]
