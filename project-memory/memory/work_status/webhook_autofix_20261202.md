
## 2026-12-02 09:01 CAS月次パイプライン 2026-11分「CSV出力 wait_for タイムアウト」(autofix)
Status: done
- 判定: 誤検知寄り(CAS側の一時停止)。cas_download.py のDLページ(共有ブラウザ9226)が 503「ただいまオンラインサービスを停止しています」を表示しており、CSV出力ボタンが存在しなかった。ログイン切れ/パスキーではない。
- 対応: コード変更なし・再実行なし。状態は進めない設計のため、次回(20分間隔)の実行で同月を自動再試行する。CAS再開後に成功するはず。
- 確認: cas_pipeline_log.txt に「=== 2026-11 の処理を開始 ===」の後エラーが続く場合は、CAS(cas.dentsu.co.jp)が開くか確認。長時間503なら本人対応。

## 2026-12-02 09:2x COMBINED.xlsx自動更新: rebuild_cas_combined_actual.py「一時ファイル検証NG(45259B)」(autofix)
Status: done(要ユーザー確認)
- 原因: 09:05 の cas_monthly_pipeline(2026-11分)が FILE1「GBC CAS実績_FY22 TO DATE.xlsx」を openpyxl で追記後、Excel再計算に失敗(cas_pipeline_log 09:06「file1の数式キャッシュ再計算に失敗した可能性」)。キャッシュ値が無く Raw YTD が 6372行→550行しか読めず、COMBINEDが45KBになりサイズ検証(MIN_VALID_SIZE 100KB)で停止。
- 本番COMBINED(267KB)は未変更・無事(ガードが正常動作)。スクリプト修正なし、再実行2回(同結果)。
- 別セッションが cas_monthly_pipeline をリトライ中(同時に触らない)。
- 直し方: ExcelでFILE1を開いて保存(再計算)→ `python3 ~/CASExport/rebuild_cas_combined_actual.py` で「[raw ytd] 6000行超」と出ればOK。
