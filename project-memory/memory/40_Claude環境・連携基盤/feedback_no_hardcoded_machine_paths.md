---
name: feedback_no_hardcoded_machine_paths
description: Dropbox共有のsettings.json/hook/スクリプトに個人Mac固有の絶対パスを直書きしない（会社Macで起動不能になった事故の再発防止）
metadata:
  type: feedback
---

`~/.claude/settings.json` は Dropbox の `.claude-sync/settings.json` へのシンボリックリンクで、会社Mac・個人Macで共有される。2026-10-30、Obsidian保管場所の変更時に hook へ `/Users/maxakisan/ICPTokyo2022 Dropbox/…` を直書きした結果、会社Mac(d14461、Dropboxは `~/dentsuDropbox Dropbox/`)で UserPromptSubmit hook が失敗し、Claude Code が一切使えなくなった。

**Why:** UserPromptSubmit hook が失敗(exit≠0)すると入力自体がブロックされ、会社Mac側から自力で直せない。
**How to apply:**
- 共有される設定・hook・スクリプトには、ユーザー名やDropbox名を含む絶対パスを書かない。
- hook は `for f in "$HOME"/*Dropbox/中村正樹/.claude-sync/…/script.py; do [ -f "$f" ] && python3 "$f" <mode>; break; done; exit 0` の形にし、ファイルが無くても必ず exit 0（入力をブロックしない）。
- スクリプト内は `Path(__file__)` 基準の相対解決にする。
- hook/パスを変更したら、他マシン(会社Mac: `dentsuDropbox Dropbox`、個人Mac: `ICPTokyo2022 Dropbox`)でも動くか、HOME差し替えで不在ケースを試してから完了とする。
- 関連: [[mac_handoff_relay]]
