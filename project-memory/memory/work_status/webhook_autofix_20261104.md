
## 2026-11-04 09:55 ChatGBC SF週次更新(weekly_salesforce_update.sh) 9224未起動(autofix)
Status: done(修正済み・再実行は翌営業日の自動起動に任せる)
- 原因: 9224(chatgpt-bot)は使用後に閉じる運用。月次 monthly_update_company.sh は ensure_bot_chrome.sh で自動起動するが、週次は port_up 判定のみで起動処理が無かった。
- 対応: weekly_salesforce_update.sh(bak_202611040955)に月次と同じ ENSURE 起動(--check || --force)を追加。bash -n OK。本番Skillへの反映を伴うため手動再実行はせず。last_run=2026-W44なので次の平日9:40のlaunchdで自動再試行される。
- 確認: 次回run_sf_weekly_*.logに「ChatGPT用ブラウザを起動できない」が出ず、last_run_sf_weekly.txtが2026-W45になる。ChatGPTのログイン切れなら要ユーザー対応。

## 2026-11-04 10:10 COMBINED.xlsx自動更新(sync_sf_record_list.py) OneDrive書込タイムアウト(autofix)
Status: 要ユーザー対応(データは復旧済み)
- 原因: OneDrive(QBR作成/Prep_SalesforceAllRecord.xlsx)へ openpyxl が直接保存する際に ETIMEDOUT/EDEADLK(OneDriveファイルプロバイダのI/O不調)。失敗のたびに本ファイルが2.5KBに切り詰められる。
- 対応: 09:49直前のバックアップ(Archive.../20260911_combined_rebuild/..._before_sync_20261104_094903.xlsx, zip検証OK)から2回復元し、正常な2.6MBに戻した。切詰め品は ..._truncated_20261104.xlsx に退避。再実行2回とも同症状のため中止。スクリプトは未変更。
- ユーザーへ: OneDriveの同期状態(メニューバーのアイコン/一時停止・エラー)を確認し、「QBR作成」フォルダを「常にこのデバイスに保持」にして同期完了後、`python3 /Users/d14461/CASExport/sync_sf_record_list.py` と `rebuild_cas_combined_actual.py` を実行。Prep_SalesforceAllRecord.xlsxが約2.6MBのままなら成功。
- 改善案(未実施): ローカル/tmpに保存後にcopyし、失敗時は自動でバックアップ復元する。

## 2026-11-04 17:25 Crosstable月次更新(update_crosstable.py --auto) node未検出(autofix)
Status: done(修正済み)
- 原因: launchdのPATHに node が無く subprocess "node" が Errno 2。10月分は同日14:50に手動実行で反映済みだったが state.json が2026-09のままで自動再試行が走っていた。
- 対応: update_crosstable.py(bak_$ts)で node 実体パス(which/ /usr/local/bin/node)を解決。state の last_list_month を 2026-10 に更新(bak あり)。データは未変更。
- 確認: 次回 crosstable_log.txt に「10月分は処理済み」。11月分は翌月に自動処理。
