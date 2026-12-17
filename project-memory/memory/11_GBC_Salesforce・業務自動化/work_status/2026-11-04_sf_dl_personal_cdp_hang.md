Status: done
# 2026-11-04 SF DL個人Mac 異常終了(CDP接続ハング)
- 原因: 9231共有ブラウザが長時間稼働で詰まり、connectOverCDPだけ完了しない(HTTP /json は応答)。SSO切れではない。11-03 01:53にも1回発生。
- 復旧: Chrome再起動→端末信頼が外れAuthenticator承認が必要(5分タイムアウト×2後、3回目で承認)→18/18成功。
- 再発防止: reports_pipeline_personal/download_all_reports.js に connectWithRecovery() 追加(30秒で接続失敗→9231のChromeをSIGTERM→再起動→Teams [WAIT] 通知→再接続)。バックアップ: download_all_reports_bak_20261104.js。再起動経路は実機未検証。
- 関連: [[salesforce_report_download_automation]]
- 検証方針(ユーザー決定 2026-11-04): 実機テストはせず、次に実際に詰まった時のログ(pipeline_log の「CDP接続タイムアウト - ブラウザ…再起動」)とTeams [WAIT] で確認する。
