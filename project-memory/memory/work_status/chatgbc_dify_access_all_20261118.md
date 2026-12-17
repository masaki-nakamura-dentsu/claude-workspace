---
name: chatgbc_dify_access_all_20261118
description: ChatGBC Dify版のWebAppアクセスを「特定メンバー(private)」から「組織内全員(private_all)」に変更(2026-11-18)
metadata:
  type: project
---
Status: done
- 局員から「Dify版に入れない」報告 → 本人指示で accessMode を private → private_all に変更。確認済み。
- 方法: 会社Mac共有ブラウザ9226のDifyコンソールで POST /console/api/enterprise/webapp/app/access-mode {appId, accessMode:'private_all'}(X-CSRF-Token必須)。App ID 047d1529-f9fb-4211-a5a9-dc45aaee90a1。
- 11/2案内メールは宛先BCCで名簿はエクスポートに無い(個別付与不可だった)。
- 残: 入れない人が残る場合はアカウント種別(非dentsu.co.jp/Okta外)を個別確認。
[[chatgbc_rename_announcement]]
