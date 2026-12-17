---
name: globalq_shokudo_viva_login_expired_20261118
description: 11/18分 GQ食堂Viva投稿失敗の原因(globalq@のサインイン切れ)と対応状況
metadata:
  type: project
---
Status: done
- 11/18 9:00 自動投稿: Teams(GBC一般)=成功、Viva=失敗(Share thoughts欄が出ない→2回再試行→[ERROR]通知)。
- 原因: 9232ブラウザの globalq@dentsu.co.jp のセッション切れ。アカウント選択→パスワード入力を要求される(MFA/パスワードは自動化不可)。
- 本人対応待ち: 9232のブラウザでViva(engage.cloud.microsoft)に再サインイン後、`ONLY=viva node ~/GlobalQPost/post_daily.js 20261118` で当日分を再投稿。
- 再発しうる: 11/19,20,25,26,27,30 のViva分も同様に落ちる可能性。
関連 [[globalq_shokudo_auto_post]]
- 本人が再サインイン後、ONLY=viva で11/18分Viva再投稿 成功(DONE通知済み)。
