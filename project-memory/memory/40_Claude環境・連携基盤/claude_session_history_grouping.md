---
name: claude_session_history_grouping
description: VS Code版Claude Code履歴を「グループ名 | MM/DD タイトル」に付け替える仕組み(スクリプト・形式・復元方法)
metadata:
  type: project
---

VS Code履歴の見づらさ対策として、全セッション(423件, 2026-12-08時点)のcustom-titleを `グループ名 | MM/DD 元タイトル` に付け替えた。【】は幅を取るため不採用(本人指示)。

- スクリプト: `~/.claude/session_groups/group_sessions.py`(無引数=dry-run、`--apply`=付与+index.html生成、`--revert`=復元)。キーワード表 RULES を直して再実行すれば付け直せる(二重付与なし)。
- 元タイトルは `~/.claude/session_groups/manifest.json`、索引は同フォルダ `index.html`。
- jsonlへの追記後にmtimeを復元している(一覧の新しい順を崩さないため)。最新セッション(実行中)は対象外。
- 16グループ: タイAI研修/DentsuCRM/PDF翻訳・AIPP/石坂MD送別/ChatGBC・アレココ/GlobalQ・食堂/AI活用・研修教材/QBR・KPI・PowerBI/勤務・経費・庶務/ナレッジ・サブリーダー/録音・人物DB/Claude環境・自動化/自動修復ジョブ(無人)/空セッション/Nidec・提案/その他。

**Why:** `/clear`でセッションを区切る運用で同名タイトルが増え、新旧が分からなくなったため。
**How to apply:** 新規セッションが溜まったら `--apply` を再実行して付与する。分類ミスはRULESを修正。関連: [[feedback_clear_request_at_end_codeblock]]

**自動実行(2026-12-08設定):** `~/.claude/settings.json` の SessionStart フックで `--apply` をバックグラウンド実行。直近10分以内に更新されたセッションは除外。設定の退避: `~/.claude/session_groups/settings.json.bak_20261208`。止める場合は SessionStart フックを削除。
