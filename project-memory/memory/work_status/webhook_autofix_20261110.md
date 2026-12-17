
## 2026-11-10 20:24 Salesforce QBR DL(個人Mac) 18本未取得
Status: needs_user
- 原因: pipeline_log.txt で全試行「SSOセッション切れを検知: myapps.dentsu.com/app/salesforce/.../sso/saml」。bot(9231)のSalesforceセッションが切れ、再ログイン(MFA)が必要。スクリプト不具合ではない。
- 対応: 自力突破不可のためコード変更・再実行なし。
- ユーザー作業: 個人Macのdentsu-work-bot(port 9231)ブラウザでSalesforce(myapps.dentsu.com経由)に再ログイン。次回20分ポーリング(次スロット)で自動補完。確認= failover_log.txt に「欠け0本」/pipeline_logにSSO切れ表示が消える。
