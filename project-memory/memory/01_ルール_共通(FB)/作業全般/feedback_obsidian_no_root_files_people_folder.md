---
name: feedback_obsidian_no_root_files_people_folder
description: Obsidian(memoryフォルダ=Vault)のルートにファイルを置かない。人物メモは人物メモ/へ。氏名はOutlook招待で確定
metadata:
  type: feedback
---
本人指示(2026-12-15): Vaultルートにファイルを置かず必ずフォルダ内へ。人物メモは `人物メモ/`(入口 `_人物一覧.md`)にまとめる。新規作成の既定先は `個人メモ`(.obsidian/app.jsonで設定済み)。
- ルート許可は MEMORY.md と各フォルダのみ。メモ類は分類フォルダか 個人メモ/ へ。
- 録音の話者の氏名は、その日のOutlook予定(calendar_events.json の requiredAttendees)で確定する。メール署名で漢字を補う。
**Why:** ルートが散らかり人物メモが探しにくかった。**How to apply:** ファイルを作る前に置き先フォルダを決める。人物を書いたら `_人物一覧.md` に1行足す。
関連: [[project_word_auto_transcribe]] [[project_people_db_koyu_kankei]]
