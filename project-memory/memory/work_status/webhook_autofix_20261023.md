
## 09:58 Salesforce QBR DL(個人Mac) connectOverCDP失敗
- Status: pending-user
- 事象: 09:38にSSOセッション切れ(WAIT通知済み)で中止→09:58の再実行でconnectOverCDP「Browser context management is not supported」。9231のChromeは起動中だが、タブが chrome://profile-picker/ のみ(プロファイル未読込状態)
- 原因: 前段のSSO切れと同根。bot用Chromeがプロファイル選択画面で止まり、Playwrightがcontext取得不可。スクリプト無編集・再実行なし
- ユーザー対応: dentsu-work-botのChromeでプロファイルを選び、MyApps経由でSalesforceへ再ログイン(MFA)→その後パイプライン再実行

## (競合コピーから統合 2026-10-30)
# webhook_autofix 2026-10-23 (N650893)
## KGI/KPIレポート定期保存 HTTP 403
Status: in_progress — 要ユーザー対応
- 09:40 実行: PDF書き出しは成功(2.5MB)、アップロードのみ403。10/21・10/22は成功(10/8のフォルダ権限変更後も成功済み)。
- 読取りのみで確認: 共有Botブラウザ(9226)のSharePoint /_api/web/currentuser 自体が UnauthorizedAccess → ブラウザ側のSharePointセッション切れ/別アカウント状態の疑い(フォルダ権限だけの問題ではない)。
- 自力ではMFA/ログインを突破しない方針のため修正せず。スクリプト変更なし、再実行なし。
- ユーザー対応: Botブラウザで https://esq365.sharepoint.com/sites/GBCarekoko を開き再ログイン。確認は `python3 ~/PowerBIExport/export_kgikpi_to_sharepoint.py --force`、または次回自動再試行(今日午後)で export_log.txt に「アップロード完了」。それでも403なら、中村アカウントのフォルダ権限(投稿)が外れていないか確認。
