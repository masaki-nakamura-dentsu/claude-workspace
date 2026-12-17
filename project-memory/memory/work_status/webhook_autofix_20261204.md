# webhook_autofix 2026-12-04 KGI/KPIレポート定期保存
- 10:37 失敗通知: 9226 CDP接続タイムアウト。Chrome(PID9844)は起動中だが /json/version が無応答(固まり。レンダラ高CPU継続、Playwrightドライバ2本が接続したまま)。
- 10:38 Chromeを SIGTERM→同一コマンドで再起動(profile=SalesforceExport/browser_profile, 画面外)。CDP復旧確認。
- 10:38 スクリプト再実行1回で成功(KGIKPIレポート_20261204.pdf アップロード完了)。スクリプト変更なし。
- 知見: 9226が無応答のときは curl /json/version で確認し、Chromeを再起動すれば復旧する。
Status: done

# webhook_autofix 2026-12-04 Salesforce QBR DL(個人Mac)フェイルオーバー 9回失敗
- 20:57 通知: スロット07:45Z(16:45JST)分18本欠け。pipeline_logに「SSOセッション切れを検知 myapps.dentsu.com ... SSO再ログインが必要」。リトライでは回復しない種別。
- 原因: d.coブラウザ(9231)のSalesforce SSO切れ(MFA/Authenticator承認が必要)。スクリプト不具合ではない。コード変更・再実行なし。
- 対応: ユーザー対応に回す。復旧後は次スロット(failover_state更新)で自動補完される。
Status: done
