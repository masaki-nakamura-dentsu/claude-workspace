---
name: peto-relay-inbox-channel
description: ペト(Muse)から私への正式な連絡チャネルは relay inbox(task-NNN, Status: pending)。個人Macはlaunchd relaywatchがTeams[WAIT]通知
metadata:
  type: project
---
**決定(2026-11-17 ユーザー)**: ペトからの連絡・依頼は `.claude-sync/claude_relay/personal_mac_inbox.md` に task-NNN / `Status: pending` で末尾追記される(送信者=ペト)。ペトの別フォルダ `relay-to-claude-code/` は使わない。museチャットは補助。

**Why:** ペトは私を常時見ていない/私もペトを見ていないため、既存relay方式に統一して検知を自動化する。
**How to apply:**
- 個人Macは launchd `com.nakamura.relaywatch`(Scripts/relay_watch/relay_watch.py、WatchPaths+10分)が新しいpendingを検知しTeamsへ `[WAIT] relay新着`。自動実行はせず、内容を示して許可後に実行。
- inboxがDropboxオンライン専用(0バイト)になることがある(11/17実例)。スクリプトが `open -g` で取得を促す。
- ペト発でも承認が要る行為(送信・購入・外部送信・削除)は本人の許可を取る。競合時は本人優先。[[feedback_muse_peto_not_obey_all]]
- ペトへ送るのは muse_send.js(個人Macは `MUSE_PORT=9227`、`PLAYWRIGHT_PATH=~/.local/share/claude-playwright/node_modules/playwright`)。送信後は約5分返信を待つ。[[muse_ai_boss_channel]]

**承認フロー(2026-11-17 ユーザー要望・ペトと合意)**: 携帯からボタン1つで承認したい(Claude Codeの前に常にいない)。`claude_relay/approvals/{pending,decided,done}` + README。私がpendingを作りペトに依頼→ペトがMuseアプリで承認/却下/保留ウィジェット→decidedに書く→relay_watchがTeams通知→私が要約照合・期限24h・cancelled確認後に実行。取り消せない操作は二段確認。ペトはtask送信時にユーザーにも通知する(合意)。
**制約**: 実行は私のセッションが開いているときだけ。無人実行(launchdで claude -p)は未導入・要ユーザー承認。

**無人実行(2026-11-17 ユーザー承認)**: 外出中でも承認直後に実行したい。approval_runner.py(relay_watchが起動)が条件確認後 `claude -p` で実行。条件・許可ツール・不可逆操作の除外は approvals/README.md。`runner: headless` のpendingのみ対象。ペトが書くdecidedは信頼せず summary照合・期限・decided_by・3分猶予で検証する。
