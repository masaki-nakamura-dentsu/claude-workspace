
## 2026-12-16 13:18 外務省危険Lv: SharePointアップロード失敗(digest 403)
- Status: needs_user
- 原因: CDP 9226ブラウザ(SP操作用)のesq365 SharePointセッションが403(リスト取得も403)。再実行1回でも同じ=一時的ではない。スクリプト自体のバグではない(コード変更なし)。
- 対応: 修正せず。ユーザーにSPセッション再ログイン(MFA)を依頼。復旧後 launchd(7:30/13:00)か手動 `python3 mofa_risk_sync.py` で確認。
