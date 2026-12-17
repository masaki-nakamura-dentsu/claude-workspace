
## 2026-11-18 13:05 外務省危険Lv(mofa_risk_sync.py) 取得失敗(autofix)
Status: done(ネットワーク断・スクリプト未変更、回復後の再実行待ち)
- 原因: 13:00〜13:03時点でこのマシンから外部全般(google.com含む)がタイムアウト。外務省側ではなく一過性のネット断(11/16 KGIKPIと同種)。
- 対応: スクリプト未変更。ネット復旧後に `/usr/local/bin/python3.14 mofa_risk_sync.py` を1回再実行すれば回復(11/17と同手順)。再実行は未実施(接続不可のため)。

## 2026-11-18 20:20 Salesforce QBR DL(個人Mac failover) 18本未取得(autofix)
Status: done(要ユーザー対応: SSO再ログイン)
- 原因: pipeline_log に「SSOセッション切れ(myapps.dentsu.com/.../salesforce/sso/saml)」。9回とも同一で、リトライでは回復しない。スロット2026-11-18T07:45Z(16:45JST)分。
- 対応: スクリプト未変更。MFA/SSOは自動突破不可のためユーザー対応。手順: 個人Macの dentsu-work-bot ブラウザ(port 9231)でSalesforceにSSOログインし直す → 次スロットのfailoverで自動補完、または download_all_reports.js --from-failover を1回手動実行。確認: pipeline_log.txt に ✅ が18本出る。
