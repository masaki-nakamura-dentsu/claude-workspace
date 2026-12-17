---
name: chatgbc_chatgpt_browser_9226_20261104
description: ChatGBC週次/月次の会社MacのChatGPT用ブラウザを9224→dentsu共有9226へ変更
metadata:
  type: project
---
Status: done (次回の週次実行で確認待ち)
- 2026-11-04 ユーザー指示: ChatGBC用はdentsu.co.jpアカウントのブラウザを使う。9226でChatGPTがdentsuアカウントでログイン済みを確認。
- 変更: weekly_salesforce_update.sh / monthly_update_company.sh / weekly_credential_update.sh の9224→9226、ensure起動処理を削除。bak_20261104b。
- 確認: 次回平日9:40のrun_sf_weekly_*.logにエラーなし、last_run_sf_weekly.txtが2026-W45。関連[[browser-account-routing]]
