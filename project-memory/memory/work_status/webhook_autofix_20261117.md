## 2026-11-17 10:50 競合社定点観測(HDY) PowerBI更新未完了(autofix)
Status: done(別セッションが対応中・ユーザー対応待ち)
- 原因: 2026-11-16 updateDefinitionで接続バインドが外れた件(詳細は 2026-11-17_hdy_powerbi_unbound_fix.md)。再バインド済み、残りは両接続のOAuth再サインインのみ。
- 対応: 本セッションでは変更なし(重複対応回避)。ユーザー操作(OAuth再サインイン)待ち。

## 2026-11-17 13:05 外務省危険Lv(mofa_risk_sync.py) 取得失敗(autofix)
Status: done(一時的障害・再実行で回復)
- 原因: 13:00の実行時に外務省XML(00A.xml, 約19MB)の取得が空(一時的。11/12と同種)。13:00台にはcurl直接・プロキシ経由とも200。
- 対応: スクリプト未変更。python3.14で再実行→ OK(国キー483/地域281/都市257、SharePoint upload 200)。skipは米国領等の既知分のみ。
- 注意: システムpython3はopenpyxl無し。python3.14で実行。

## 2026-11-17 16:35 競合社定点観測(HDY) PowerBI更新依頼失敗(autofix・2回目)
Status: done(別セッションが作業中のため変更なし・要ユーザー確認)
- 通知は15:42JST。HDY再設計セッション(2026-11-17_hdy_powerbi_full_redesign.md)が同時間帯にupdateDefinition(第2弾)を実施中で、バインド外れ(DMTS_MonikerWithUnboundDataSources)再発かrefresh上限の可能性。未検証(認証がaicon 9229ブラウザ必須、並行作業と競合回避)。
- 対応: 変更なし。再バインド手順は 2026-11-17_hdy_powerbi_unbound_fix.md 追記(14:20)参照。

## 2026-11-17 16:36 競合社定点観測(HDY) PowerBI更新依頼失敗(autofix・3回目、同一通知15:42JST)
Status: done(重複・変更なし)
- 16:33の記録と同一件。再設計セッションが15:24JSTにrefresh手動実行(Completed)した直後で、短時間の更新重なり(429/上限)の可能性。次のPAフロー定期実行の成功で確認すること。変更なし。
