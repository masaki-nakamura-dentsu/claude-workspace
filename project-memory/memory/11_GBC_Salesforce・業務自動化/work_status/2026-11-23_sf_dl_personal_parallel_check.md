Status: done
# 2026-11-23 個人MacのSF DL: 並列確認 + ENOENT全滅の根本原因修正
- 並列: 個人Mac版は1本目逐次→残りCONCURRENCY=5で並列(会社Mac版Pythonは逐次)。
- 全滅(0/18×3回、10/20・11/4-5にも発生)の原因: `--from-failover`経路のTeams事前確認が、同じ9231に2本目の`chromium.connectOverCDP`を張り(TEAMS_PORT==PORT=9231、閉じない)、Chromeのダウンロード保存先を2本目の一時フォルダ(playwright-artifacts-LLBIiO)に上書き → 本体接続のdownload.saveAsが自分のフォルダを探してENOENT。ファイル自体は完走してLLBIiOに残っていた(ユーザー観察「開き直すとDLが再開」はChrome側の見え方)。手動/--retry-missing(Teams確認なし)経路が成功していたのもこのため。
- 修正: `download_all_reports.js` のTeams確認を既存`context`流用に変更(2本目接続なし)。バックアップ `download_all_reports_bak_20261123.js`。
- 回収: `--retry-missing` 手動実行で18/18成功(10:51、並列5)。
- 未検証: `--from-failover`経路(Teams確認あり)での実機。次回フェイルオーバー/定時で要確認。
- 関連: [[sf_reports_qbr_download_automation]]
