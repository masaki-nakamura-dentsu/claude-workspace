---
name: shared-skills-setup
description: 共有スキルの置き場(.claude-sync/skills)と各Macへのリンク手順。スキル一覧と追加のしかた
metadata:
  type: reference
---

2026-11-16 作成。実体は `.claude-sync/skills/<name>/SKILL.md`(Dropbox同期)、各Macで `Scripts/install_skills.sh` を実行すると `~/.claude/skills/<name>` へsymlinkされる(冪等、既存の実体は触らない)。

**一覧(15)**: dentsu-html(2026-11-18追加。電通HTMLデザイン、f_dentsu_html_design_rules) / codex-direct / dentsu-pptx / deck-writing-style / file-versioning / browser-automation-rules / teams-notify / powerbi-excel-verification / photo-culling-develop / image-gen-prompting / gbc-salesforce-jci-import / mac-relay-handoff / power-automate-work / chatgbc-agency-os / skill-creator(marketplace版をコピー)。

**運用**: スキルの正本はmemoryの feedback 群。ルールが変わったらmemoryとSKILL.mdの両方を直す。新規スキルは必ず `.claude-sync/skills/` 内に作り、install_skills.sh を再実行。会社Macへの導入は relay の task-skills-install で依頼済み(結果待ち)。
**スキル化していないもの**: 常時守る短いルール(CLAUDE.mdに残す)、1回きりの案件。候補は次の依頼で追加(2026-11-16時点で主要案件はスキル化済み)。

2026-11-18: dentsu-html を会社Macでリンク済み。個人Macは2026-11-21にリンク済み(relay task-dentsu-html-skill done)。Windowsは未確認。
