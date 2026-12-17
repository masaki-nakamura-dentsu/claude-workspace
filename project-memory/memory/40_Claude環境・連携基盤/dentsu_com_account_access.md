---
name: dentsu_com_account_access
description: 旧 masaki.nakamura@dentsu.com(別テナント)のOutlook/Teamsを確認する手順。専用ブラウザ9233、会社Mac
metadata:
  type: reference
---

2026-12-16 旧 masaki.nakamura@dentsu.com が復旧。会社Mac(d14461)に専用ブラウザを作り、ユーザーが手動ログイン(MFA)済み。

- ブラウザ: ポート9233 / `~/.chrome-profiles/dentsu-com-bot`(dentsu.co.jpの9226とは混ぜない)。落ちていたら `open -na "Google Chrome" --args --remote-debugging-port=9233 --user-data-dir=$HOME/.chrome-profiles/dentsu-com-bot` で再起動。ログインが切れたらユーザーに手動ログインを依頼。
- メール: `OUTLOOK_ACCOUNT=com ~/.local/bin/outlook list|read`(lib.jsで切替)。
- Teams: `NODE_PATH=$HOME/.local/share/claude-playwright/node_modules node ~/dentsuDropbox\ Dropbox/中村正樹/.claude-sync/Scripts/dentsu_com/teams_com_list.js`(チャット一覧)。URLは teams.cloud.microsoft。
- 現状: 受信はGlobal Q配信・GoToチケット通知・外部メルマガ程度。Teamsは自分宛て+Cybozu Malaysiaのみ。
- 自動蓄積(2026-12-16設定): launchd `com.nakamura.emailsynccom` が1時間ごとに `Scripts/dentsu_com/run_sync_com.sh`(sync_outlook_com.js)を実行 → `~/OutlookExport/parsed_emails_com.jsonl`(受信トレイ最新60件、subject|from|dateで重複除外、account=dentsu.com)。ログ `~/OutlookExport/launchd_com_*.log`。送信済みは未対応。9233のログインが切れると止まる→ユーザーに再ログイン依頼。

関連: [[browser_account_routing]] [[dentsucrm_dotcom_account_followup_20261214]]

## Teams自動蓄積(2026-12-16設定)
- launchd `com.nakamura.teamssynccom` が1時間ごとに `Scripts/dentsu_com/run_sync_teams_com.sh`(sync_teams_com.js)を実行 → `~/TeamsExport/data/teams_messages_com.jsonl`(account=dentsu.com, chat/mid/author/date/text、chat|midで重複除外)。左レール表示中のチャットのみ(Copilot/下書き除外)。初回126件。ログ `~/OutlookExport/launchd_teams_com_*.log`。
- 既知: 連投メッセージはauthorがnullになることがある。レール外の古いチャット・チームチャンネルは未対応(増えたらsync_teams_com.jsを拡張)。
