
## 2026-11-16 09:12 KGIKPI権限同期 同期失敗(autofix)
Status: done(一時的障害・誤検知寄り)
- 原因: 09:10のSP goto(_api/web/title)が net::ERR_ABORTED(ナビゲーション競合の一過性)。変更なし(安全側で停止)。
- 対応: スクリプト未変更。09:10:28にDRY再実行→ログイン有効・差分0で正常。次回定期実行で自然回復見込み。再発が続く場合はgotoをfetch方式に変える検討。

## 2026-11-16 11:00 KGI/KPIレポート定期保存 PDF保存失敗(autofix)
Status: done(一時的ネットワーク断)
- 原因: 09:56開始→ネットワーク未接続が300秒続き10:49に失敗(一過性。通知送信も同時に名前解決失敗)。
- 対応: スクリプト未変更。10:57にネット復旧確認後、手動再実行1回→10:59 PDF書き出し・アップロード完了(KGIKPIレポート_20261116.pdf)。

## 2026-11-16 11:15 ChatGBC週次SF更新の失敗(自動修復)
Status: done (再実行は継続中)
- 原因: QBR用 sfreportspipeline の download_all_reports.py (PID14870) が9:00から2h超ハング(ログ9:03以降無更新、new_page: Connection closed)。pipeline.lock を握り続け、週次更新(9:56)と9:30リトライが多重実行防止で中止。
- 対応: PID14870を SIGTERM で1回停止(ロックはPID生存確認式なので自動解除)。weekly_salesforce_update.sh を1回再実行(11:13開始、バックグラウンド、ログ run_sf_weekly_20261116.log)。スクリプト編集なし。
- 注意: 13:00リトライ(launchd_1300retry)で QBR側が再度ハングしないか要観察。再発するならPlaywright接続切れ(9226 Chrome)対策としてdownload_all_reportsに全体タイムアウトの追加を検討。

## 2026-11-16 11:40 ChatGBC SF: Skill反映後の照合で不一致(自動修復)
Status: in-progress(再実行中)
- 原因: 11:13開始の再実行で cases_apac_01.md(1.4MB)のSkill保存が HTTP 500 Internal Server Error(ChatGPT側の一過性)。他6ファイルは一致、apacのみ旧版(1397180B)のまま。
- 対応: スクリプト未変更。11:40に --force で1回再実行(apacのみ差分として再反映される想定、同ログ run_sf_weekly_20261116.log)。再度500なら翌営業日の定期実行に任せるか、apacの分割を検討。
