
## 2026-09-27T08:48:21+09:00
Status: blocked
What: カレンダー自動保存フロー(Power Automate)から新しいスナップショットが140時間届いていない。最新はcalendar_snapshot_20260921040808_5000.csv。Power Automateポータルでフローの実行履歴・オン/オフ・接続の期限切れを確認してください。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-09-27T13:04:43+09:00
Status: done
What: カレンダー自動保存フローの新規スナップショット受信が再開した(calendar_snapshot_20260927040316_5000.csv)。
Next: —

## 2026-10-05T07:40:40+09:00
Status: blocked
What: カレンダー自動保存フロー(Power Automate)から新しいスナップショットが114時間届いていない。最新はcalendar_snapshot_20260930041655_5000.csv。Power Automateポータルでフローの実行履歴・オン/オフ・接続の期限切れを確認してください。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-10-05T08:00:44+09:00
Status: done
What: カレンダー自動保存フローの新規スナップショット受信が再開した(calendar_snapshot_20261004040912_2000.csv)。
Next: —

## 2026-10-13T08:12:24+09:00
Status: blocked
What: カレンダー自動保存フロー(Power Automate)から新しいスナップショットが115時間届いていない。最新はcalendar_snapshot_20261008041842_2000.csv。Power Automateポータルでフローの実行履歴・オン/オフ・接続の期限切れを確認してください。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-10-13T08:32:24+09:00
Status: done
What: カレンダー自動保存フローの新規スナップショット受信が再開した(calendar_snapshot_20261012040314_5000.csv)。
Next: —

## 2026-10-31T01:20:24+09:00
Status: blocked
What: カレンダー同期(sync_calendar_export.py)が2時間以上、同じスナップショット(calendar_snapshot_20261030040306_2000.csv, calendar_snapshot_20261029040103_0.csv, calendar_snapshot_20261029040204_1000.csv, calendar_snapshot_20261030040157_1000.csv, calendar_snapshot_20261030040055_0.csv, calendar_snapshot_20261029040246_2000.csv)を読み込めず停止中。対話セッションで `cd ~/CalendarExport && python3 sync_calendar_export.py` を手動実行すれば即座に解消する既知の問題(OneDrive File Provider、continuous_data_capture_setup参照)。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-10-31T16:19:17+09:00
Status: blocked
What: カレンダー同期(sync_calendar_export.py)が2時間以上、同じスナップショット(calendar_snapshot_20261031040148_2000.csv, calendar_snapshot_20261031040031_0.csv, calendar_snapshot_20261031040223_3000.csv, calendar_snapshot_20261031040249_4000.csv, calendar_snapshot_20261031040114_1000.csv, calendar_snapshot_20261031040305_5000.csv)を読み込めず停止中。対話セッションで `cd ~/CalendarExport && python3 sync_calendar_export.py` を手動実行すれば即座に解消する既知の問題(OneDrive File Provider、continuous_data_capture_setup参照)。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-10-31T18:16:39+09:00
Status: done
What: カレンダー同期の停止状態が解消し、正常に戻った。
Next: —

## 2026-11-02T21:10:03+09:00
Status: blocked
What: カレンダー同期(sync_calendar_export.py)が2時間以上、同じスナップショット(calendar_snapshot_20261102044219_5000.csv)を読み込めず停止中。対話セッションで `cd ~/CalendarExport && python3 sync_calendar_export.py` を手動実行すれば即座に解消する既知の問題(OneDrive File Provider、continuous_data_capture_setup参照)。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-11-03T15:27:10+09:00
Status: blocked
What: カレンダー同期(sync_calendar_export.py)が2時間以上、同じスナップショット(calendar_snapshot_20261103040106_1000.csv, calendar_snapshot_20261103040142_2000.csv, calendar_snapshot_20261103040035_0.csv, calendar_snapshot_20261103040310_5000.csv, calendar_snapshot_20261103040250_4000.csv, calendar_snapshot_20261103040224_3000.csv)を読み込めず停止中。対話セッションで `cd ~/CalendarExport && python3 sync_calendar_export.py` を手動実行すれば即座に解消する既知の問題(OneDrive File Provider、continuous_data_capture_setup参照)。
Next: 次回同期成功まで、または手動での対話実行待ち

## 2026-11-03T15:55:10+09:00
Status: done
What: カレンダー同期の停止状態が解消し、正常に戻った。
Next: —

## 2026-11-05T08:45:57+09:00
Status: done
What: カレンダー同期の停止状態が解消し、正常に戻った。
Next: —

## 2026-11-06T08:40:05+09:00
Status: done
What: カレンダー同期の停止状態が解消し、正常に戻った。
Next: —

## 2026-11-07T13:26:40+09:00
Status: done
What: カレンダー同期の停止状態が解消し、正常に戻った。
Next: —

## 2026-11-07T13:35+09:00
Status: done
What: ペトの指摘(カレンダー同期失敗7件、11/6 18:26〜継続+11/7 13:15新規6件)に対し、個人Macの対話セッションで sync_calendar_export.py を手動実行して解消。.sync_failure_state.json は {}。ペトへ報告済み(個人Mac 9227のmuseにログイン)。
Next: 再発したらペトが報告。

## 2026-11-07T13:50+09:00
Status: done
What: 手動実行なしで直るよう根本対策。原因=launchd配下プロセスのIOPOL_MATERIALIZE_DATALESS_FILESがOFFでErrno 11。sync_daemon.py/sync_calendar_export.py/sync_power_automate_export.pyでsetiopolicy_np ON。デーモン再起動後、GoogleDrive側の従来失敗していた削除が成功し効果確認。詳細 memory fix_errno11_dataless_iopolicy。
Next: 次の新規スナップショット同期でカレンダーが自動で通ることを確認(失敗記録が空のままか)。
