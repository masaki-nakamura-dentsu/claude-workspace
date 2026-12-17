---
name: feedback_outlook_mac_draft_creation
description: 会社MacのOutlookで添付付きメール下書きを作る方法(.emlは閲覧専用になる)
metadata:
  type: feedback
---
.eml を `open` しても閲覧専用ウィンドウになり、編集も下書き保存もできない(2026-11-19 OpenAI資料送付で失敗)。

**Why:** X-Unsent付き.emlはOutlook for Macで編集可能な下書きにならない。
**How to apply:** AppleScriptで `make new outgoing message`(subject/plain text content)→`make new recipient`/`cc recipient`→`make new attachment ... {file:(POSIX file p)}`→`open msg` で作成ウィンドウを開く。`save msg`は不可、保存は本人が⌘S(osascriptのキー送信は不許可)。大きい添付(~20MB超)はDropbox共有リンクも検討。関連: [[openai_pitch_japan_materials_20261119]]
