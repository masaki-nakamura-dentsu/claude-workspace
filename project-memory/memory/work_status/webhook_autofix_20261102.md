
## 2026-11-02 06:05 メール同期停止 (20261101185817488-59920.txt ほか計3件 dataless)
- 同じ夜間dataless再発パターン。`cat`/python readはEDEADLK(errno11)で再DLされず、`open -g`(3件のみ)→20秒待ち→headで確認後、sync_power_automate_export.py 手動実行1回。スクリプト変更なし。
- Status: done

## 2026-11-02 06:15 週次AIダイジェスト claude呼び出し失敗 (stderr空)
- 調査: claudeバイナリ(VS Code拡張 2.1.312)は存在。api.anthropic.com への疎通は現在OK(HTTP404=到達)。同ログ直前に teams_notify の DNS解決失敗(nodename nor servname)があり、06:13時点はスリープ復帰直後等でネットワーク不通だった可能性が高い(一過性)。
- 切り分け用に claude -p "say ok" を入れ子実行したが応答せず120秒超でタイムアウト(headless入れ子のため検証不能)。スクリプト変更なし。
- 再実行せず: 成功時はTeams自分チャットへ投稿されるため、二重投稿リスク(10/19の知見)を避けた。次回定期実行で回復するか確認。
- Status: done (要確認: 次回実行結果)

## 09:00 AgencyOS月次更新 CCS取得失敗(個人Mac) connectOverCDP Timeout
- Status: pending-user
- 原因: Bot Chrome(dentsu-work-bot, port 9231)が3日連続稼働でハング(10/26と同症状)。/json/versionは応答するがws接続後に無応答。
- 対応: Chromeをkill→同プロファイルで画面外(-2500,-2500)再起動。CDP接続はOKに回復。スクリプト無編集。
- 単体テスト(fetch_ccs_raw.js)は150秒で出力なしのまま終了=CCS(m1-panel-explorer)のSSO切れ/ログイン待ちの可能性。再実行は未実施(月次は last_run 未更新のため次回launchdで再試行)。
- ユーザー対応: 9231のChromeでCCS Explorerにログインし直し。確認: 再度 monthly_update.sh --force 実行で run_20261102.log に surveys=N が出ること。
- 再発傾向: Bot Chromeの長期稼働ハング(10/26,11/02)。定期再起動の仕組みが望ましい。

## 09:14 ChatGBC月次更新 CCSカタログ生成失敗 (raw_20261102/surveys.json なし)
- 同日09:00の件(CCS取得失敗・Bot Chrome 9231)の続き。--force再実行でfetchが出力なし(CCS SSO切れ疑い)→generateが存在しないraw_20261102を読んでFileNotFound。生成側の不具合ではない。
- スクリプト無編集・再実行なし。Status: pending-user(CCS Explorerへ9231のChromeで再ログイン→monthly_update.sh --force、run_20261102.logにsurveys=Nが出れば回復)

## 09:25 ChatGBC月次更新 ChatGPT用ブラウザ(9229)が起動していない
- 原因: 9229のChrome(chatgpt-work-bot)が未起動(再起動後など常駐していなかった)。
- 対応: 画面外(-2500,-2500)で同プロファイルを起動(背景throttle無効フラグ付き)。CDP応答OK、chatgpt.com の /backend-api/conversations=200(ログイン有効)を確認。スクリプト無編集。
- monthly_update.sh の再実行はせず(09:00/09:14の件=CCS取得失敗が未解決のため、ユーザーが9231でCCS再ログイン後に --force 実行)。
- 再発予防案: 9229をlaunchd等で常駐起動(未実施)。
- Status: done (9229側は回復。月次全体は上記pending-userに依存)

## 12:45 週次AIダイジェスト 実行失敗 (Locator.evaluate Timeout: get_by_placeholder("メッセージを入力"))
- 状況: weekly_ai_digest.py は11:45に別セッションが編集済み。12:44:44に別プロセスが手動再実行を開始(digest_manual_20261102.log、実行中)。今回の通知はその直前の失敗分。
- 判断: 二重投稿リスク(10/19の知見)と他セッションとの競合を避け、スクリプト無編集・再実行なし。
- 原因候補: 共有ボットブラウザのTeamsで自分チャットの入力欄が出ない(ログイン切れ/ページ未描画)。手動実行結果で判断。
- Status: pending-user (手動実行が失敗した場合、ボットChromeのTeamsに再ログインが必要)

## 2026-11-02T21:20+09:00 カレンダー同期停止(autofix)
Status: blocked
What: 個人Macで sync_calendar_export.py を1回手動実行 → calendar_snapshot_20261102044219_5000.csv(OneDrive、0バイトのdataless)が EDEADLK(Resource deadlock avoided)で読めず。cat での再DLも同エラー。headless(launchd配下)からはOneDrive File Providerのhydrateが通らない。run_sync.sh/ログは /Users/d14461 パス=会社Mac運用。スクリプト自体の不具合ではない(修正なし)。
Next: 対話ターミナル(GUI)で `cd ~/CalendarExport && python3 sync_calendar_export.py` を実行。Finderで該当CSVを開くのも可。

## 21:11 メール同期停止(autofix, sync_power_automate_export.py)
Status: pending-user
- 原因: OneDrive Inbox の 20261102095633265-869470.txt が dataless で、headless からの cat が EDEADLK(Resource deadlock avoided)。カレンダー同期の同日件と同根(File Provider hydrate がGUIセッション外で通らない)。
- 対応: cat で再DL1回のみ試行→失敗。スクリプト無編集・同期再実行なし。
- ユーザー対応: 対話ターミナルで `cd ~/OutlookExport && python3 sync_power_automate_export.py`(またはFinderで該当txtを開く)。確認: parsed_emails.jsonl の更新時刻が更新される。
