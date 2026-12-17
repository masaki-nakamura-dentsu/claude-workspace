
## 2026-11-09T09:40+09:00 週次AIダイジェスト 自動修復 (N650893/d14461)
Status: done
- 症状: 自分チャット着地確認に3回失敗(title='バンドやろうぜ')。Mac起動直後(9:21)でdaemonとレール操作が競合した一過性の可能性が高い。再実行1回目は着地OKだが `clipboard.write` が "Document is not focused"(最小化ウィンドウ)で失敗。
- 修正: weekly_ai_digest.py に CDP `Emulation.setFocusEmulationEnabled` を追加(OSフォーカスは奪わない)。バックアップ weekly_ai_digest.py.bak_202611090935。
- 再実行2回目で投稿成功(8トピック)、アーカイブ AI関連Teams_週次ダイジェスト_20261109.md 保存。
- 教訓: 起動直後の着地失敗は一過性のことがある。clipboard系の失敗はフォーカスエミュレーションで回避。

## 2026-11-09T09:58+09:00 ChatGBC SF週次更新(weekly_salesforce_update.sh) 失敗通知 (N650893/d14461)
Status: done
- 症状: 9:40起動時「QBR用のSalesforce自動DLが実行中のため中止」→ NG通知。download_full_history.py が QBR側 download_all_reports.py(--slot 09:00, 9:30開始, PID 6882)と排他で中止。
- 判定: 排他制御による想定動作の一過性衝突。週次スクリプトは平日9:40に「今週未実施なら」再起動する設計(11/5は成功済みだがW46は未実施)ため、明日以降自動で再試行される。スクリプト変更なし・再実行なし(DL実行中のため)。
- 教訓: 月曜はQBR DL(09:00スロット)が長引くと9:40の週次SF更新と衝突しやすい。W46が水曜までに未完了なら要確認。

## 2026-11-09T17:45+09:00 COMBINED.xlsx自動更新 rebuild_cas_combined_actual.py 失敗 (N650893/d14461)
Status: done
- 症状: `No module named 'jaconv'`。download_all_reports.py は subprocess で sys.executable を使うため、launchd(Python 3.14)以外のpythonで手動実行(17:35)すると jaconv/openpyxl 不足で失敗する。
- 対応: /usr/local/bin/python3(3.14, jaconv/openpyxl有)で rebuild を1回再実行→成功(Actual 6292行書込)。保険として jaconv(純Python)を /usr/bin/python3(3.9)のuser siteへコピー(openpyxlは3.9に無いので3.9単体では不十分)。スクリプト変更なし。pip installはネットワークで停止したため中止。
- 教訓: パイプラインの手動実行は /usr/local/bin/python3 (3.14) で行う。
