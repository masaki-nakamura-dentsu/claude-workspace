
## 2026-12-11T12:40+09:00 Salesforce QBR DL(個人Mac) 18本未取得 要ユーザー対応
Status: done
What: 12/11 00:36〜03:18の9回とも pipeline_log に「SSOセッション切れを検知(myapps.dentsu.com)」。12/10と同じ原因(Salesforce用ブラウザ d.co.jp のSSO切れ)。自動突破不可のためスクリプト変更・再実行なし。
Next: ユーザーが d.co.jp ブラウザでSalesforceに再ログイン→次スロットで自動補完。確認は pipeline_log.txt に「SSOセッション切れ」が出なくなること。2日連続のため、SSO有効期間短縮の可能性あり。

## 2026-12-11T20:25+09:00 Salesforce QBR DL(個人Mac) 18本未取得(別スロット07:45分) 要ユーザー対応
Status: done
What: 12/11 17:19〜19:59の9回(UTC 08:18〜10:59)も全て「SSOセッション切れを検知(myapps.dentsu.com)」。3日連続。スクリプト変更・再実行なし。
Next: d.co.jp ブラウザでSalesforceに再ログイン→次スロットで自動補完。確認は pipeline_log.txt に「SSOセッション切れ」が出なくなること。
