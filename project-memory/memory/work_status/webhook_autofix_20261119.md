
## 2026-11-19 09:15 KGIKPI権限同期(sync_folder_viewers.py) PBIトークン取得不可(autofix)
Status: done(要ユーザー対応: 9226ブラウザでPower BIに再サインイン)
- 原因: 9226ブラウザの app.powerbi.com/home が login.microsoftonline.com(アカウントにサインイン)へ飛ぶ=PBIセッション切れ。再実行1回も同じ(スクリプト未変更)。変更なし(安全側)。
- 対応: MFA/ログインは自動突破不可。手順: 9226ブラウザで app.powerbi.com にサインインし直す → 翌営業日9:10に自動回復、または `/usr/local/bin/python3.14 sync_folder_viewers.py` で確認。確認: kgikpi_folder_sync.log に DRY/APPLY 行が出る(FAILでない)。

## 2026-11-19 09:35 Teams取込デーモン(teams_daemon.py) ログイン確認できず停止(autofix)
Status: done(要ユーザー対応: 9226ブラウザでTeamsに再サインイン)
- 原因: 9226ブラウザのTeamsタブが login.microsoftonline.com(アカウントにサインイン)で止まっている=Teamsセッション切れ。09:22に page破損→再接続→10分ログイン待ちでアボート。9226ブラウザ自体は稼働中、デーモンは停止中。08:30までは正常ポーリング。
- 対応: MFA/ログインは自動突破不可のためスクリプト変更・再実行なし。同日のKGIKPI(PBI)切れと同根(9226のMS系セッション切れ)の可能性大。
- 手順: 9226ブラウザのTeamsタブでサインイン(MFA)→ `launchctl kickstart gui/$(id -u)/com.nakamura.teamsdaemon`。確認: daemon_log.txt に「ログイン確認。ポーリング開始。」が出る。
