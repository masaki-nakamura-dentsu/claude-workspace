
## 2026-11-20 12:40 Salesforce QBR DL(download_all_reports.py) 再実行後も6件失敗(autofix)
Status: done(コード変更なし/次回16:45枠で自動再試行)
- 原因: 当日9:00枠でネットワーク不安定(ERR_NETWORK_CHANGED/ERR_INTERNET_DISCONNECTED、10:29と12:09付近)+レポートビルダーiframe未検出が重なった一過性障害。12:39以降は同スクリプト内で他レポートが成功=SFセッション・接続は回復済み。
- 対応: スクリプト未変更。手動再実行を試みたが「他のインスタンス実行中」で多重実行防止により即終了(後処理中)。再実行は実質0回。
- 確認: 16:45枠後に pipeline_log.txt の「パイプライン終了」の失敗件数が減っているか。失敗が続く場合はネットワーク(VPN/Wi-Fi切替)を確認。

## 2026-11-20 12:46 Salesforce QBR DL(個人Mac failover_check.js) 6本未取得(autofix)
Status: done(修正済み・コード変更なし)
- 原因: 11:01〜12:22JST頃SSOセッション切れ(pipeline_logに「SSO再ログインが必要」)で、補完9回が全滅。上の12:40の「ネットワーク不安定」判断はpython版の別件の可能性。こちらはSSO。
- 対応: 欠け6本のみ `download_all_reports.js --retry-missing <6 ID>` を手動1回実行。12:43にAuthenticator push→承認済みで通過し、12:46に6/6成功。スクリプト・state未変更。
- 知見: SSO切れ時は再実行でAuthenticator pushが来る。承認されないと失敗し続ける。
