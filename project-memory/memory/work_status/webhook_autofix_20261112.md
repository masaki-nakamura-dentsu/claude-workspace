
## 2026-11-12 13:55 外務省危険Lv(mofa_risk_sync.py) 取得失敗(autofix)
Status: done(一時的障害・再実行1回で回復)
- 原因: 13:11の実行時に社内プロキシ(proxy1.dentsu.co.jp:8080)経由の取得が失敗(一時的)。直接接続はこのMacでは不可(プロキシ必須)。13:51時点でプロキシ経由200。
- 対応: スクリプト未変更。plistと同じPython3.14で再実行→ OK(国キー483/地域281/都市257、SharePoint upload 200)。skipはプエルトリコ等の既知の海外領のみ。
- 注意: システムのpython3にはopenpyxlが無い。手動実行は /Library/Frameworks/Python.framework/Versions/3.14/bin/python3 を使う。
