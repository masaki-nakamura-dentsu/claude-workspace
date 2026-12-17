# KGIKPIレポート 更新履歴(アップデート情報)のしくみ
Date: 2026-11-09 / Machine: d14461
Status: in progress(Excel作成・SPへ保存済み、Power BI取込・ページ作成が未)
- 方式(本人了承): アレココSPのExcelテーブル→PBIで取込→「更新履歴」ページ。更新者は本人+Claude(Claudeが下書き・追記)。10/7(リリース)以降の分を記録。
- 保存先: https://esq365.sharepoint.com/sites/GBCarekoko /sites/GBCarekoko/DocLib1/KPI／KGIレポート_定期保存/GBC_KGIKPI更新履歴.xlsx(本人が貼ったURLのd=GUID=このフォルダ。権限=管理職限定+中村投稿)。シート「更新履歴」、テーブル名「更新履歴」、列=日付/区分/対象ページ/内容/注意点。11行(10/7〜11/6)。
- 区分: 新機能/改善/修正/データ/運用。追記はExcelのテーブル末尾に行を足す(上書きで作り直さない)。
- 作成: scratchpad mk.py / up.py(REST AddUsingPath, 9226 botのCookie)。
Next: PBIにExcel取込(Power Query Online)→更新履歴ページ→本人が下書きを確認。列見出し「今年合計」変更の実施確認後に追記。案件ランキング修正DAX(10/7)の適用有無は未確認。

## 続き(2026-11-09 午後)
Status: in progress
- ユーザー依頼: ①ファイル名を GBC_KGIKPIダッシュボード更新履歴.xlsx に ②フォルダ閲覧者=PBIダッシュボード閲覧者に揃え、今後も自動で揃う運用 ③校閲した書き方を今後踏襲(memory feedback_kgikpi_update_history_style) ④漏れの再チェック(列見出し変更・案件ランキング修正は完了済と回答)。
- ①: REST rename は HTTP 423(ユーザーがExcelを開いておりロック)。閉じてもらってから再実行。
- ②現状: PBIセマンティックモデルRead以上=山本高之・高橋(tet.takahashi)・木村(tkimura)・石坂・和田幸子・中牧里香・荒川(t-arakawa)+Entraグループ35419f65(ライン管理職)・754b1613(名称未解決)、Admin/Contributor=中村・aicon・山田。フォルダ権限は中村では読めない(403)。aicon用ブラウザ(9228、ヘッドレス)はSharePoint未ログイン→本人にaiconのログイン(MFA)を依頼する必要。10/8時点のフォルダ閲覧=ライン管理職グループ・マネジメント職グループ(1629b91f)・石坂・木村・山本。
- 自動化案: PBI dataset users(正)→フォルダ閲覧者へ差分反映するスクリプトを launchd 日次。PBI取得失敗時は何もしない、対象はこのフォルダのみ、中村(投稿)・aicon(フルコントロール)・所有者は不変、変更時はTeams通知+ログ。
- ④漏れ候補(Excel追記予定): 10/7 ★CAS貢献_部別_月別に前年実績列を追加 / 10/7 案件ランキング棒グラフ(同名案件複数ID)修正 / 10/7 案件名紐付け表(Crosstable)更新の月次自動化 / 11/6 列見出し「今年実績合計」→「今年合計」 / 月次データ反映(9月分10/5取込、10月分11/4確定・11/5更新)は日付要確認。最終行(11/6スライサー)は丁寧語のまま→新文体に直す。

## 完了(2026-11-09 13:15 / d14461)
Status: done(残: Power BI取込・更新履歴ページ作成は未着手のまま)
- ①改名済み(GBC_KGIKPIダッシュボード更新履歴.xlsx)。②漏れ5件(10/7前年実績列・案件ランキング修正・紐付け表月次自動化、11/5 10月分データ、11/6 列見出し)を日付順に挿入、最終行を常体に。現在16行。
- ③フォルダ権限をPBI(Read以上)に一致: 追加=山田桂太・高橋哲夫・和田幸子・中牧莉香・荒川友宏・GBC(MD)グループ(754b1613)、削除=GBC(マネジメント職)(1629b91f)。aiconの9228ブラウザ(~/.chrome-profiles/aicon-bot)でログイン後に実行。
- 自動化: `.claude-sync/Scripts/kgikpi_folder_sync/sync_folder_viewers.py`(--applyで反映、なしは差分表示)。launchd `com.nakamura.kgikpifoldersync` 毎日9:10。PBI(9226)→SP(9228)。不変=GBC所有者・中村・aicon。PBI取得失敗/5件未満は何もしない、削除4件以上は停止。変更時INFO、ログイン切れWAIT、失敗ERROR(Teams)。ログ ~/Library/Logs/kgikpi_folder_sync.log。9228が落ちていればheadlessで自動起動(ログインはプロファイルに残る)。
- 未確認: aiconのSPセッション寿命(切れたらWAIT通知→再ログイン)。更新履歴に「閲覧者をPBIに統一」行は未追記(要望あれば)。

## 続き(13:30)
- 更新履歴Excelに11/9「閲覧者をPBIに統一」を追記(17行)。
- pbix `~/Downloads/KGIKPI レポート (2).pbix` を解析(展開先 scratchpad/pbix_x): PBIR形式、17ページ、DataModel内蔵(インポート)、DatasetId bae9c380 / ReportId fdf185d9。「過去のキャプチャ記録」(5540778c…)にはtextbox2つのみ(見出し「Update情報」+アレココフォルダのリンク)。ページ順は16番目(用語定義集の前)。
- 方針: Excel取込はDesktopのPower Query(SharePoint.Files→Excel.Workbook)が必要=本人作業。テーブル追加後、PBIRでページ名変更+表ビジュアルを私が作る案を提示。

## 続き(14:00) ★ユーザーはブラウザ版のみ(feedback_powerbi_browser_only 4度目の再発を記録)
- ユーザーがPower Query Onlineで「更新履歴」クエリ作成済み(モデルに表あり)。
- 私のバグ: openpyxlの ws.cell(r,c,None) は既存値を消さない → 注意点が2行ずれていたのを修正済み(E7/E11)。**空欄を書くときは .value=None を明示。** 更新履歴テーブルのみ拡張リフレッシュ(POST refreshes {type:full,objects:[{table:'更新履歴'}]})で再読込、17行/注意点6件を確認。
- 追記のたび: Excel更新→この拡張リフレッシュでPBIに即反映できる(スクリプト scratchpad rf.py)。
- Next: ユーザーがブラウザ編集モードで「過去のキャプチャ記録」→「更新履歴」改名+表ビジュアル配置(手順提示済み)。完了後に確認。

## 続き(夕方・再開) / d14461
Status: done
- ユーザーがブラウザ版で保存した結果を確認: 公開レポートのページ16番目が「更新履歴」(旧「過去のキャプチャ記録」)。9226 botでスクリーンショット確認: 見出し+アレココリンク+表(日付/区分/対象ページ/内容/注意点、新しい順)が表示、17行。
- 以後の追記: Excelに行追加→拡張リフレッシュ(scratchpad rf.py の方式)でPBIに即反映。

## 2026-11-11 KGIKPI権限同期 RA 403 調査(会社Mac)
Status: 原因特定、aiconの再ログイン待ち
- 原因: aicon用ブラウザ(9228)のSharePointセッション切れ。currentuser まで403(権限喪失ではない)。未認証だとリダイレクトでなく403が返るため、旧判定(URL一致)をすり抜けて ERROR 通知になっていた。
- 対応: sync_folder_viewers.py に currentuser≠200 → LoginNeeded(WAIT通知)を追加(bak_20261111)。
- 本人作業: 9228(~/.chrome-profiles/aicon-bot)でaiconにSharePointへ再ログイン(MFA)。ログイン後は翌9:10に自動復旧、またはスクリプト手動実行。
- (09:40追記) aicon(9228)のSPセッションはセッションCookieで、Chrome終了で消える(restore_on_startup=1でも保持されず確認済み)。運用=9228のChromeを落とさず常駐させる。再起動/落下でログイン切れ→WAIT通知→headed Chromeで再ログイン(`--user-data-dir=~/.chrome-profiles/aicon-bot --remote-debugging-port=9228`)。注意: sync_folder_viewers.py を実行するとheadlessを自動起動するので、再ログイン前にスクリプトを走らせない(headedがheadlessに吸収される)。2026-11-11 09:38 再ログイン済み、DRY差分ゼロ確認。
- (2026-11-11 ユーザー依頼) KGIKPI更新履歴フォルダに中村へ「フル コントロール」を追加付与(aicon 9228経由、HTTP 200、既存の「投稿」も維持)。以後、中村本人のアカウントでも権限の閲覧・管理が可能。同期スクリプトの不変対象(KEEP)に中村が入っているので外されない。
- (2026-11-11 09:49 ユーザー依頼) 同期スクリプトのSP接続を aicon(9228) → 中村(9226) に切替(bak_20261111_02)。PBIもSPも9226の同一ブラウザ。ensure_aicon_browser呼び出しは削除、aicon 9228 Chromeは停止。DRY差分ゼロ確認。ログイン切れ時はWAIT「SPログイン切れ(中村/9226)」→9226のブラウザで再ログイン。上の「9228常駐」運用は不要になった。
