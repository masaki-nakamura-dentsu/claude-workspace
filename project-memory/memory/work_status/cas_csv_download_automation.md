# CAS CSV自動ダウンロード

## 2026-08-17T15:20:00+09:00
Status: done
What: ユーザーの依頼を受け、CAS「汎用検索」の全項目CSV自動ダウンロードを実装。共有ボットブラウザ(d14461, port 9226)がCASに既にSSO済みであることを確認、月指定でperiodを書き換えるPlaywrightスクリプトを作成し、2026-06/2026-07で件数の異なる正しいCSVが取得できることを検証済み。スクリプトは ~/CASExport/download_cas_csv.sh、詳細は memory/10_GBC_QBR・KPI・PowerBI/cas_csv_download_automation.md。
Next: PowerBI(Raw YTD)への取り込み方法は未着手・未決定。ユーザーが希望すればPower Query「フォルダから結合」方式か、既存Excelへのマージ方式のどちらかを次回相談。

## 2026-08-17T16:15:00+09:00
Status: done
What: ユーザーから振替利益の統合要否・過去のアップデート方法・保存先変更(CAS集計/<月>フォルダへ)の依頼を受け、完全自動の月次パイプラインを構築。過去の手動更新スクリプト(~/Downloads/cas_raw_ytd_append_with_split_onedrive_v2.py)を発見しロジックを完全移植、7月データで実ファイルと数値・行順とも完全一致することを検証。振替利益は通常の全項目CSVに既に含まれておりロジック変更不要と判明(6月のサンリオ案件で実証)。中村さんに「完全自動でよいか」確認の上、launchdジョブ(com.nakamura.caspipeline)を構築・登録し、確定日(3/6/9/12月=翌月第3営業日、他=翌月第2営業日、jpholiday使用)に自動でCASダウンロード→変換→利益スプリット反映→GBC CAS実績_FY22 TO DATE.xlsx(半角変換)とCAS集計_クライアント_件名別_final(全角)の両方へ追記する仕組みが稼働開始。ビジネスデー計算は実際の過去確定日(6月=7/3、7月=8/4)と完全一致を確認済み。詳細は memory/10_GBC_QBR・KPI・PowerBI/cas_csv_download_automation.md。あわせて、ユーザーがPowerBI作業を自分で行う方針に転換(トークン節約目的)したため feedback_token_conscious_powerbi.md を作成。
Next: 初回の実運用は2026-09-02(8月分確定日)以降。その翌朝以降にログ・本番ファイルを確認すること。

## 2026-08-17T16:35:00+09:00
Status: done
What: 中村さんの依頼でTeams Webhook通知を追加(既存の[[teams_webhook_powerautomate]]を再利用)。月次処理成功時/確定日なのに0件の場合/エラー時それぞれに通知を送るよう cas_monthly_pipeline.py の send_teams() を実装。urllib経由はこのPythonビルドのCA証明書ストア不備でSSL検証エラーになったためcurl経由に変更して解決。テスト送信し、中村さんがTeamsで実際に受信したことを確認済み。
Next: パイプライン一式(ダウンロード→変換→利益スプリット→2ファイル追記→Teams通知)は構築・検証完了。あとは2026-09-02(8月分確定日)以降の初回実運用を待つのみ。

## 2026-08-24T00:00:00+09:00 (JSTタイムスタンプ概算)
Status: done
What: 中村さんから「社外にいる場合、BIG-IP Edge Clientは起動するだけで自動接続される」と確認を得たため、cas_download.py の download_month() 冒頭に ensure_bigip_connected()(open -g -a "BIG-IP Edge Client" → 8秒待機)を追加。社内/接続済みでも無害。構文チェック済み、実際の社外オフライン実行での検証はまだ。
Next: 2026-09-02(8月分確定日)の実運用時、その日中村さんが社外にいた場合にログで動作確認。

## 2026-09-02T11:33:02
Status: done
What: 自動パイプラインが2026-08分のCAS実績を確定日を迎えて自動取得。87行、振替利益合計0円、利益スプリット11行反映。file1/file2へ追記完了。
Next: —

## 2026-09-02T14:30:00 (継続セッション、13:16の更新完了~14:30頃まで)
Status: in_progress（PowerBI側の反映が未解決のまま、ユーザーがチャットを一旦閉じて別チャットで再開予定）
What: 上記11:33の初回実運用で3件の重大バグを発見・修正済み（詳細は[[cas_csv_download_automation]]本体メモリ参照）：
  1. CSVヘッダー行位置が検索条件欄の行数変動でずれてパースエラー → 動的検出に修正
  2. find_last_data_row/existing_monthsがread-onlyモードの1セルずつアクセスで極端に遅い(10分以上)→ iter_rows()ベースに高速化
  3. openpyxl保存で数式セルのキャッシュ値が全消失する既知バグ → _xlsx_recalc_fix.py(fix_and_recalc)を~/CASExport/にコピーし、cas_monthly_pipeline.pyのfile1追記後に自動で呼ぶよう統合済み
  さらに、途中でlaunchdの20分間隔自動実行と手動実行が同時に走り本番ファイル二重書き込みしかけたため両方kill、launchdは最終的に再load済み。
  自分(masaki.nakamura)のOneDrive上の「QBR作成/GBC CAS実績_FY22 TO DATE.xlsx」は8月分95行(¥29,687,397)を含む正しい状態に修復・確認済み。
  **その後、Power BIの「GBC数字管理レポート」ワークスペースのRaw YTDテーブルが実際に参照しているのは、自分のOneDriveではなく yamada_keita_dentsu_co_jp（山田啓太さん）のOneDrive上の同名ファイル
  （https://esq365-my.sharepoint.com/personal/yamada_keita_dentsu_co_jp/Documents/Shared Projects/GBC戦略企画部・見込/QBR作成/GBC CAS実績_FY22 TO DATE.xlsx）だと判明**。
  ユーザーいわく「山田さんから共有フォルダとして自分のOneDriveに同期されており内容は同じはず」とのことで、CAS実績データ最終更新日時マーカーのタイムスタンプ(11:32/11:33)は一致していた。
  しかしPower BIを4回（11:30計画済み、12:09/12:32/13:16オンデマンド）更新しても、DAXクエリでの検証（EVALUATE ROW/SUMMARIZECOLUMNSで計上年=2026×MONTH(計上月)=8を確認）では2026年8月データが一貫して0件のまま（2026年計は¥215,633,242＝1〜7月分のまま変わらず）。
  一方Excel Online（山田さんのファイルを直接ブラウザで開いた版）では一時「最終行6114、8月データ含む」ように見えたが、その後Power Query Editor（オンライン版、TMDLビュー経由「クエリの編集」）でRaw YTDクエリのソースM式を確認したところ、プレビューには見覚えのないデータ（受発注ヘッダNo「202201615338」のような"H10-"接頭辞なしの数字のみ形式、クライアント名「味の素(株)」「オイスターソース競合調査」）が表示されており、原因は特定できていない。矛盾する観測結果がある状態。
Next（次のセッションで最初に行うべきこと）:
  1. まずDAXクエリ（①EVALUATE ROW("2026年8月_件数",CALCULATE(COUNTROWS('Raw YTD'),'Raw YTD'[計上年]=2026,MONTH('Raw YTD'[計上月])=8),...) ）で再度8月データの有無を確認する。
  2. まだ0件なら、時間経過（SharePoint/Power BI側キャッシュ）で解決したかを見る。解決していなければ、Power Query「クエリの編集」で見えた不可解なプレビューデータ（味の素/オイスターソース等）が何なのか要調査（別シート？別ステップ？意図しないマージ結果？)。
  3. 自分(masaki.nakamura)のOneDrive側ファイルは既に正しい状態なので再修復は不要。
  4. launchdジョブ(com.nakamura.caspipeline)は正常にload済み、次回9月分は10/5確定予定。
  5. cas_monthly_pipeline.py / cas_pipeline_lib.py / _xlsx_recalc_fix.pyの今回の修正はコミット済み（gitではなくファイル直接編集、バックアップ等は取っていないので変更差分はファイル内コメントで確認可能）。

## 2026-10-05T08:00
Status: in_progress
What: ユーザー「CASデータ更新されているはずなので処理進めて」。9月分(確定日10/5)の自動パイプラインは07:41に初回起動したがCSV出力ボタン待ちでタイムアウト。原因はCAS側が503「オンラインサービス停止中」(朝のメンテ)。パイプラインは状態を進めず20分毎に自動リトライするため、完了待ちの監視をバックグラウンドで開始。
Next: 完了後、追記行のP列(DATEVALUE)が埋まっているか(9/3修正の初回本番検証)と、両ファイルの9月分件数・金額をスポットチェック。

## 2026-10-05T08:10
Status: in_progress
What: ユーザー提示のCAS稼働時間(平日9-24時、土日祝・深夜早朝は非稼働)に合わせ、cas_monthly_pipeline.pyに稼働時間ゲート(cas_online_now)を追加。時間外は待機ログのみでエラー/Teams通知を出さない。単体テストで平日7:41=False、9:00/23:59=True、土曜・10/12祝日=False確認済み。
Next: 9:00以降の次回実行で9月分取り込み→完了監視は継続中。

## 2026-10-05T09:02:50
Status: done
What: 自動パイプラインが2026-09分のCAS実績を確定日を迎えて自動取得。91行、振替利益合計0円、利益スプリット9行反映。file1/file2へ追記完了。クライアント名マッピング: 要確認(自動登録せず、新規クライアントの可能性):
  ・MBC Game Studio Ltd（SP1 20269月 MGS Launch PR (Japan) 利益-61,410円）
  ・NISSIN FOODS(U.S.A.)Co.,Inc.（SP2 20269月 日清食品 米国ｷｬﾝﾍﾟｰﾝ ﾀﾞﾝﾀﾞﾀﾞﾝ 制作費(映像回り) 利益6,052,083円）
Next: —

## 2026-10-05T09:02:58
Status: done
What: 自動パイプラインが2026-09分のCAS実績を確定日を迎えて自動取得。91行、振替利益合計0円、利益スプリット9行反映。file1/file2へ追記完了。クライアント名マッピング: 自動登録したクライアント名変換:
  ・(株)ﾄﾗｽﾄﾊﾌﾞ → ﾄﾗｽﾄﾊﾌﾞ
  ・日本たばこ産業(株) → 日本たばこ産業
要確認(自動登録せず、新規クライアントの可能性):
  ・MBC Game Studio Ltd（SP1 20269月 MGS Launch PR (Japan) 利益-61,410円）
  ・NISSIN FOODS(U.S.A.)Co.,Inc.（SP2 20269月 日清食品 米国ｷｬﾝﾍﾟｰﾝ ﾀﾞﾝﾀﾞﾀﾞﾝ 制作費(映像回り) 利益6,052,083円）
Next: —

## 2026-10-05T09:10
Status: done
What: ユーザー「CASのデータ更新始めて」→9:00過ぎに手動実行し9月分取り込み完了(09:02の定時実行と重なったが重複ガードでスキップ、二重追記なし)。CSV111行→変換91行、スプリット適用後97行。売上397,162,120/売上総利益57,456,572円がCSV変換後・file1(GBC CAS実績_FY22 TO DATE.xlsx)・file2(final20261005.xlsx)で完全一致。file1のP列(DATEVALUE)は97行全て数式入り・再計算後2026/9/1→9/3修正の本番初回検証OK。振替利益0円。クライアント名自動登録2件(ﾄﾗｽﾄﾊﾌﾞ、日本たばこ産業)、要確認2件(MBC Game Studio Ltd、NISSIN FOODS(U.S.A.))。スプリット未マッチ10件はログ上の通知(他月分依頼と推定、未精査)。
Next: 要確認クライアント2件のマッピング判断はユーザー。

## 2026-10-05T09:08
Status: done
What: (1) 新規クライアント登録: ユーザー指示で MBC Game Studio Ltd / NISSIN FOODS(U.S.A.)Co.,Inc. を独立クライアント(調整後名=元名、C列CAS=Y)としてClient Name_CAS_SF_FY22 TO DATE.xlsx Listの1184/1185行に追加→再計算、未登録0件。(2) 「未マッチ10件」は管理表の他月(6-8月)依頼を全件未マッチ扱いしていたノイズ。9月依頼3件(ホーユー H10-2608042240 -1,416,249 SP2→AP2 / MBC H10-2609000051 SP1→SP1・AP2折半 / バンナム H10-2609046603 AP2→SP2・SP1・AP2)は全て正しく反映済み。cas_monthly_pipeline.pyで当月依頼のみ未マッチ判定、cas_pipeline_lib.pyで未マッチ0なら古い「利益スプリット確認」シートを削除するよう修正。本番2ファイルからノイズシート削除、9月97行/売総57,456,572円・P列再確認OK。バックアップ: Archive - Data for Tableau/20261005/ (_01付き)。
注意: MBCは依頼元金額2,380,460に対しCAS実績売総2,319,050で、差額-61,410がSP1に残る(合計は不変)。ユーザーに報告済み。

## 2026-10-05T09:15
Status: done
What: 「PowerBI反映と各部GMに送るExcelは出来ているか」→ PowerBIはService定時更新(平日11:30/17:00)待ちでまだ未反映(9時台時点)。GM送付用Excel=パイプラインが作るCAS集計 final<日付>.xlsx(8月分も9/2にfinal20260902を「集計済みExcel」として山本高さんへ送付→山本さんが各GMへ転送する運用、メール履歴で確認)。final20261005はopenpyxl保存でピボットのキャッシュ値が空だったため、Excel(AppleScript open→refresh all→save)で全更新。Rev/Sales YTD_Pivotの9月列が部別合計含め一致(売総57,456,572/売上397,162,120)。Combinedシート(1-5月のみ)とClient Name_Pivot(空)は前版9/11と同じ既存状態のため触らず。更新前コピー: Archive - Data for Tableau/20261005/..._before_pivot_refresh.xlsx。送付メール用の9月利益ランキングTOP8を作成しユーザーへ提示(送信はユーザー本人)。
Next: 11:30以降にPowerBI反映確認。ピボット更新をパイプラインに組み込むかは未提案。

## 2026-10-05T09:20
Status: done
What: ユーザー指示「MBCは折半指示なので元金額・スプリット金額を修正しPowerBI/Excelも修正」。CAS実績売総2,319,050(売上3,619,050-原価1,300,000)に合わせ、①GBC利益スプリット管理表 Requests 13行目 元金額H=2,319,050、J/L=1,159,525(差額0のまま、SplitRequestsテーブルA1:S14維持)②GBC CAS実績_FY22 TO DATE.xlsx Raw YTD N6162=0/N6163(SP1)=N6164(AP2)=1,159,525③final20261005.xlsx Raw YTD N1276-1278同様+ピボット再更新。全てExcelアプリ(AppleScript)で直接セル編集(openpyxl経由を避け書式・テーブル・ピボット保全)。9月合計57,456,572不変、部別SP1 4,711,283/AP2 10,384,433に。青字(FF0000FF)・P列DATEVALUE維持確認。バックアップ: Archive - Data for Tableau/20261005/*_before_MBC_fix.xlsx。
Next: PowerBIは次回Service定時更新(11:30/17:00)で反映。

## 2026-10-05T09:40
Status: done
What: ユーザー質問「ホーユー9月スプリット依頼は-140万なのにExcelで-49万」→スプリット(H10-2608042240、SP2→AP2 -1,416,249)は正しく適用済み。Rev YTD_PivotでAP2を展開したホーユー行=-488,022は、同月AP2の別案件(H10-2609001183 シエロ9月分 +578,227、H10-2609002988 VPON広告 +350,000)との合算。SP2側ホーユー計-1,398,245は6月/8月実施分の赤伝(-945,651/-496,020等)による。
副次発見・修正: 9月追記97行が全て青字になっていた(append時に直前行=8月スプリット行の青字書式を継承)。cas_pipeline_lib.pyで非スプリット行はfont.color=Noneに戻すよう修正(bak_20261005_01)、scratch検証OK。本番2ファイルの9月行をExcel(AppleScript)で黒字化+スプリット9行のみ青字に戻し、合計57,456,572・P列不変を確認。final20261005のRev YTD_PivotはAP2が展開状態で保存されている(ユーザー閲覧時の操作と推定、未変更)。

## 2026-10-05T12:45
Status: done
What: 管理表Requests 14行目に資生堂 2026 Q3 Global Media Central Fee(H10-2511043790、9月、AP2→AP3全額 3,119,976、小川GMメール依頼)が追加→事後反映。CAS実績のQ3行売総は3,049,995で、差額69,981は同月AP2計上のQ2案件(H10-2511043776 9月 +69,981)分=依頼額はQ2残分込み。パイプライン同ロジック(Q3行N=3,049,995-3,119,976=-69,981、直下にAP3 +3,119,976行を挿入、両行青字)で反映→AP2純増減0/AP3 +3,119,976。GM送付用はfinal20261005を開いていたExcelを閉じ(保存済み確認)、final20261005_01.xlsxとして新規作成・ピボット更新。file1(GBC CAS実績_FY22 TO DATE.xlsx)はRaw YTD 6118/6119行に同処理(P列DATEVALUE維持)。9月98行・売総57,456,572・売上397,162,120不変、AP2 10,384,433→7,264,457、AP3 6,125,000→9,244,976。9月TOP8再集計(資生堂Q3がAP3 3,119,976で5位)。バックアップ: Archive - Data for Tableau/20261005/*_before_shiseido_Q3.xlsx。
Next: PowerBIは17:00のService定時更新で反映。

## 2026-10-05T12:50
Status: done
What: ユーザー「ok, task end」で資生堂Q3事後スプリット反映セッション終了。
Next: 17:00 PowerBI定時更新でAP3 9,244,976を確認(任意)。

## 2026-11-04T09:07:50
Status: done
What: 自動パイプラインが2026-10分のCAS実績を確定日を迎えて自動取得。75行、振替利益合計0円、利益スプリット4行反映。file1/file2へ追記完了。クライアント名マッピング: 要確認(自動登録せず、新規クライアントの可能性):
  ・(株)ﾃﾚﾋﾞ東京 (ﾅﾙﾄ作業)（SP1 202610月 【NARUTO｢RASENGAN｣】NYCC_配布物制作 利益504,900円）
  ・(株)ﾊﾞﾝﾀﾞｲﾅﾑｺｴﾝﾀｰﾃｲﾝﾒﾝﾄ（SP1 202610月 【NARUTO】IP PJT企画検討･制作進行 利益1,000,000円）
  ・(株)ﾌﾗｯｸﾞ（SP1 202610月 【NARUTO｢RASENGAN PJ｣】NYCC_PM費 利益352,500円）
  ・MINISO LAND JAPAN(株)（SP2 202610月 MINISO_制作管理費_会場 利益1,222,500円）
【Crosstable】[2026-11-04T09:07:50] 2026-10分の受発注設定リストはまだ届いていません(ローカルOutlookエクスポートで確認)。
Next: —

## 2026-11-04T09:40
Status: done
What: 10月分CAS確定(11/4)。9:00稼働時間前でlaunchd待ちだったため9:06に手動実行→75行+スプリット4行(78行)をfile1/final20261104_01.xlsxに追記。10月 売上318,583,371/原価283,684,347/売総34,899,024(AP1 2.12M,AP2 10.72M,AP3 3.08M,BD 1.28M,SP1 6.18M,SP2 11.52M)。1-9月は前回ピボットと一致。final20261104_01のピボットはExcelが「すべて更新」「pivot cache refresh」で毎回クラッシュ(-609)し未更新(10月列なし)→GM送付用は値ベースの別ファイル「GBC各部GM送付用_CAS実績_26年10月_20261104.xlsx」(CAS集計/、サマリー+AP1〜SP2各部シート)を新規作成。要確認クライアント4件(テレ東ナルト作業/バンダイナムコ/フラッグ/MINISO LAND)は自動登録せず。中牧さんの公式確定メールは未着のため突合は未実施。
Next: 公式確定メール着後に34,899,024と突合。final20261104_01のピボット更新不能の原因調査(任意)。

## 2026-11-04T09:25
Status: done
What: ①新規クライアント4件をClient Name_CAS_SF List(1186-1189行)に登録(ﾃﾚﾋﾞ東京(ﾅﾙﾄ作業)→ﾃﾚﾋﾞ東京、ﾊﾞﾝﾀﾞｲﾅﾑｺｴﾝﾀｰﾃｲﾝﾒﾝﾄ→ﾊﾞﾝﾀﾞｲﾅﾑｺﾎｰﾙﾃﾞｨﾝｸﾞｽ(既存慣例)、ﾌﾗｯｸﾞ、MINISO LAND JAPAN)。fix_and_recalcが失敗しE列キャッシュ986件消失→`open -a`でExcelに開かせcalculate full+saveで復旧(未計算0)。バックアップ Archive/20261104/..._before_1104.xlsx。②final20261104_01→final20261104にリネーム、cas_pipeline_lib.make_dated_filenameが前版の_NNを引き継ぐ不具合を修正(bak_20261104)。③file1(GBC CAS実績_FY22 TO DATE)に10月78行・売総34,899,024あり。PowerBIはService定時更新(11:30/17:00)待ち。④final20261104のピボット(Rev YTD_Pivot等)は10月未反映: Excel 16.114.3がpivot cache refreshで毎回クラッシュ(-609)、10/5版コピーでも再現=ファイルでなくExcel側の問題。refreshOnLoad=1のファイルは開くだけで落ちる。
Next: 11:30以降PBI反映確認。ピボット更新はExcel復旧(再インストール/更新)かLibreOffice経由を要検討。
- 2026-11-04 Excel起動時クラッシュ対応: final20261104/final20261005_01のrefreshOnLoadをXMLから除去(バックアップ=Archive/20261104/*_before_refreshfix)、AutoRecovery/SavedState削除。起動・ファイルを開く動作は正常、ピボット更新(cache refresh)だけ依然クラッシュ(-609)。

## 2026-11-04T10:00
Status: done
What: ユーザーが個人Macでピボット更新したfinal20261104.xlsxをAirDrop→内容確認(Raw YTD1406行一致、Rev/Sales/Cost pivotに10月あり、売総34,899,024一致、refreshOnLoadなし)→CAS集計/の現行ファイルに上書き。上書き前はArchive/20261104/*_before_pivotrefresh.xlsx。PowerBIはユーザーが手動更新済み。
Next: PowerBIの10月表示確認(任意)。

## 2026-11-04T10:30
Status: done
What: 山本高之さん(10/29 Teams「月曜に いつもの各部利益エクセル」)分を、ユーザーが10月分GM送付Excelとして送付済み。ユーザー『task end』で10月CAS取込・GM Excel・新規クライアント登録・ピボット更新の一連を終了。
Next: PowerBI 10月表示確認(任意)、Excel 16.114.3のピボット更新クラッシュ(会社Mac)は未解決(個人Macで更新する運用)。

## 2026-11-04T09:50
Status: done
What: PowerBI更新エラー(DataFormat.Error 10942, Raw YTD参照のGBC CAS実績_FY22 TO DATE.xlsx)の原因=9:06のfile1追記後のExcel再計算・保存が未完了で、生のopenpyxl形式(空inlineStrセル78+空nセル518、P列キャッシュ値なし)のまま共有されていた。空セルのXML属性を除去→Excelで開いて全再計算・保存で修復(10月78行・売総34,899,024、P列空0、sharedStrings復活)。バックアップ: Archive/20261104/GBC CAS実績_FY22 TO DATE_before_pqfix.xlsx。再発防止: _xlsx_recalc_fixでExcel起動待ちを最大60秒に延長(bak_20261104)、cas_monthly_pipelineで再計算失敗時にTeams WARN通知を追加。
Next: OneDrive同期後にPowerBIを手動更新して成功確認。

## 2026-11-04 (PBI更新エラー再報告 10942 / 10:06JST実行分)
Status: done
What: ユーザーが10:06JSTのService更新失敗ログを再提示。ローカルのfile1(GBC CAS実績_FY22 TO DATE.xlsx, 09:48 Excel保存)を再検査: zip正常、inlineStr 0、`<v/>`はt="str"の空文字結果のみ(正常)、9シート読込可。→ローカルは健全。失敗は修復前(openpyxl形式)の版をService側が読んだ(OneDrive→SharePoint同期遅れ)と判断。
Next: ユーザーにPowerBI手動更新を依頼。再度失敗ならSharePoint上のファイルをDLして検査。

## 2026-11-04 (SharePoint側が壊れた版のまま→手動アップロード)
Status: done
What: SharePoint上のfile1がv73(9:06, 10KB)の壊れた版のままで、OneDrive同期が詰まっていた(これが10:06の失敗原因)。ブラウザからの上書きは同期自身のロックで不可。ユーザーが手動アップロードし、セマンティックモデルを手動更新中。教訓: PBI更新エラー時はSharePoint側のサイズ/更新日時(REST _api/web/GetFileByServerRelativePath、9226のbrowser経由)を先に確認する。
Next: 更新成功の確認。

## 2026-11-04 (再発防止の実装)
Status: done
What: PBI更新成功を確認。~/CASExport/pbi_source_check.py + sp_verify.js を新設し、cas_monthly_pipeline.pyの最後(Crosstable後)に組込み(バックアップ .bak_20261104b)。ローカル形式検査+SharePointサイズ一致(最大15分待ち)、NGならTeams WARN。手動実行も可。memory feedback_pbi_source_check_before_refresh。

## 2026-12-02T09:06:55
Status: done
What: 自動パイプラインが2026-11分のCAS実績を確定日を迎えて自動取得。80行、振替利益合計0円、利益スプリット0行反映。file1/file2へ追記完了。クライアント名マッピング: 自動登録したクライアント名変換:
  ・伊藤忠商事(株) → 伊藤忠商事
  ・全日本空輸(株) → 全日本空輸
  ・第一三共ﾍﾙｽｹｱ(株) → 第一三共ﾍﾙｽｹｱ
要確認(自動登録せず、新規クライアントの可能性):
  ・(株)ﾊﾟﾝ･ﾊﾟｼﾌｨｯｸ･ｲﾝﾀｰﾅｼｮﾅﾙﾎｰﾙﾃﾞｨﾝｸﾞｽ (ﾏｰｹﾃｨﾝｸﾞ作業)（AP1 202611月 Crimtan 11月 利益78,720円）
  ・DENTSU IMAGINATION SHANGHAI CO.,LTD.（AP2 202611月 CLAMP展 中国開催  MG 利益3,800,000円）
  ・Dentsu UK Limited（BD 202611月 AI seed funding – AIQQQ/BX Planner 利益10,436,000円）
  ・Dream Express Co.,Ltd. (ｺﾝﾃﾝﾂ投資案件)（AP2 202611月 CLAMP展ﾀｲ 開催準備費用精算 利益750,000円）
  ・TIKTOK PTE.LTD.（AP2 202611月 TikTok LIVE FEST|ｱﾜｰﾄﾞﾌﾟﾛﾃﾞｭｰｽ(11月) 利益216,750円）
  ・ｿﾌﾄﾊﾞﾝｸ(株)（AP2 202611月 ﾊﾞｽｹｯﾄﾗｲﾌﾞ 海外PoC ﾌｨﾘﾋﾟﾝKOL 利益90,000円）
【Crosstable】[2026-12-02T09:06:55] 2026-11分の受発注設定リストはまだ届いていません(ローカルOutlookエクスポートで確認)。
【Power BIソース】NG: Power BI更新は待ってください
GBC CAS実績_FY22 TO DATE.xlsx: 最終保存がExcelではない(openpyxl形式のまま)
GBC CAS実績_FY22 TO DATE.xlsx: inlineStrセル66193件(openpyxl形式)
GBC CAS実績_FY22 TO DATE.xlsx: 数式キャッシュ値なし94156件
Next: —

## 2026-12-02 11月分取り込み (Status: done)
- 9:04に手動実行(9:00直後はCAS 503→数分で復旧)。80行、スプリット0件、file1/file2追記完了。file1再計算は初回失敗→`fix_and_recalc(wait=180)`で再実行しPBIソース確認OK(SharePoint同期済み)。
- 要確認クライアント6件(自動登録せず): Pan Pacific Intl Holdings/DENTSU IMAGINATION SHANGHAI/Dentsu UK/Dream Express/TIKTOK/ソフトバンク。
- Crosstable: 11月分の受発注設定リスト未着のため未更新。
- 12/2 追記: クライアント名寄せ(ユーザー指示)。ｿﾌﾄﾊﾞﾝｸ(株)→ｿﾌﾄﾊﾞﾝｸｸﾞﾙｰﾌﾟ / TIKTOK PTE.LTD.→Bytedance / ドン・キホーテ表記を廃止しﾊﾟﾝ･ﾊﾟｼﾌｨｯｸ･ｲﾝﾀｰﾅｼｮﾅﾙﾎｰﾙﾃﾞｨﾝｸﾞｽに統一(List E640, E1195)。残り未登録: DENTSU IMAGINATION SHANGHAI, Dentsu UK, Dream Express。SF側(Prep_SalesforceAllRecord等)にはドン・キホーテ表記が残る。
- 12/2 追記: 残り3件(DENTSU IMAGINATION SHANGHAI/Dentsu UK/Dream Express)を独立クライアントとして登録。未登録0。
- 12/2 追記: SF側「株式会社ﾊﾟﾝ･ﾊﾟｼﾌｨｯｸ…ﾎｰﾙﾃﾞｨﾝｸﾞｽ」(Prep_SalesforceAllRecord 4件)がList未登録だったので追加。SF側「株式会社ﾄﾞﾝ･ｷﾎｰﾃ」(SF案件3/貢献実績1/貢献見込1/COMBINED Forecast)はList行640経由でパンパシに変換される。
- 12/2 PBI更新+確認: セマンティックモデル「GBC数字管理レポート」を9:33更新完了(ブラウザ9226、一覧の「今すぐ更新」)。レポート「CASデータ更新日」=9:06反映。CAS実績_案件別内訳ページで案件名(空白)=35.8M(11月Crosstable未更新が原因とみられる)。クライアント名スライサーにBytedance・DENTSU IMAGINATION SHANGHAI反映を確認。ﾊﾟﾝ･ﾊﾟｼﾌｨｯｸ/ﾄﾞﾝ･ｷﾎｰﾃの有無は未確認(スライサー検索が絞り込まれず)。認証トークンをストレージから取る方法は拒否された(使わない)。次: 受発注設定リスト着信でCrosstable更新→PBI再更新→(空白)解消確認。Status: open
- 12/2 UKスプリット確認: 二重計上ではなく未反映。11月CAS Dentsu UK(H10-2610051488)はBD 10,436,000円が全額残り。申請(11/17メール: 元BD 10.5M→BD 5.25M+SP1 5.25M)が管理表Requestsに無い(管理表xlsxは11/5 9:38から更新なし。集英社H10-2611009101(11/9)も未反映)。→ユーザーに「Requests追記+11月を事後訂正(元行ゼロ化青字+移動先行追加、2ファイル)」の可否を確認中。Status: open

## 2026-12-02T09:49:04
Status: done
What: 自動パイプラインが2026-11分のCAS実績を確定日を迎えて自動取得。80行、振替利益合計0円、利益スプリット3行反映。file1/file2へ追記完了。クライアント名マッピング: 未登録クライアント名なし。
【Crosstable】[2026-12-02T09:49:04] 2026-11分の受発注設定リストはまだ届いていません(ローカルOutlookエクスポートで確認)。
【Power BIソース】NG: Power BI更新は待ってください
GBC CAS実績_FY22 TO DATE.xlsx: 最終保存がExcelではない(openpyxl形式のまま)
GBC CAS実績_FY22 TO DATE.xlsx: inlineStrセル66222件(openpyxl形式)
GBC CAS実績_FY22 TO DATE.xlsx: 数式キャッシュ値なし94158件
Next: —
- 12/2 スプリット反映完了(Status: done、残: 集英社): 管理表に集英社(H10-2611009101)とUK申請を追記→11月を再取り込み。UKは反映(BD -64,000+5,250,000/SP1 5,250,000)。集英社は11月CASデータに該当ヘッダNoが無く未マッチ(CAS計上待ち)。再発防止: split_mail_sync.pyをprocess_month冒頭に組込(bak: cas_monthly_pipeline.py.bak_20261202)。PBI再更新実施。旧file2は CAS集計_old/20261202_スプリット反映前/ へ退避。

## 2026-12-02 中牧さん実績との突合 (Status: done)
- 中牧さん12/2 10:10「【原価】26年11月実績送付」(添付xlsx、outlook_cli `download_xlsx_attachment.js "中牧" 0 <path>` で取得)と取り込み済み11月をヘッダNo単位で突合: 売上201,573,249/原価164,222,629/売総37,350,620で完全一致、案件差異0(中牧80行、当方82行=UKスプリットで+2)。部別はBD/SP1のみ差(UK 5.25M移動、スプリット前後の違い)。
- 集英社: 11月はSP1のH10-2611016128(250,000)のみ。中牧ファイルにもスプリット申請のH10-2611009101は無く、11月CAS未計上。AP2には無い(集英社7〜11月は全てSP1)。
- 次: 山本高さんへ更新完了連絡(下書き)→「いつものExcel」(各部GM送付用/KGIKPI系)を前回作成物から特定して作成。Status: open
- 12/2 「いつもの各部利益エクセル」=山本高さん10/29 Teams依頼、前回は `GBC各部GM送付用_CAS実績_26年10月_20261104.xlsx`(サマリー+AP1〜SP2各部シート、値ベース)と特定。11月版を `CAS集計/GBC各部GM送付用_CAS実績_26年11月_20261202.xlsx` として作成(生成スクリプト: scratchpad make_gm.py、元データ=final20261202のRaw YTD 2026年)。売上201,573,249/原価164,222,629/売総37,350,620(中牧さん実績と一致)、YTD売総375,026,855。10月分はH10-2511043776(資生堂Q2残)19,255がAP2→AP3に移っており前回版と差(AP2 10,719,742→10,738,997、AP3 3,075,000→3,055,745)。山本高さんへの更新完了連絡は下書き提示済み(送信は本人)。Status: done(KGIKPI系は別物と判断、未作成)
- 12/2 追記: GM送付用11月版をDropboxにもコピー(Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/GM会毎月レポート/、元はOneDrive-電通のCAS集計=本人は入れない)。「いつもの」の候補は2つ: ①GM送付用(値ベース、11/4にTeams返信で送付、添付名はexport不可で未確定) ②final<日付>.xlsx(ピボット版、7/3・9/2・10/5はメール返信で「集計済み/GM展開用Excel」として添付)。final20261202のRev/Sales/Cost pivotは10月までで11月未反映(Excelでピボット更新が必要、10月分表示も旧値)。集英社(H10-2611009101)未反映の注意書きを山本さん連絡に入れる方針。Status: open
- 12/2 「いつもの」=②final(ピボット版)と確定(ユーザーが11/4送付=Downloads/final20261104 (1).xlsx と特定)。final20261202のピボット更新に成功: 会社MacでもpivotCacheDefinitionのrefreshOnLoad="1"を除去したコピーをExcel(AppleScript open→refresh all→save)で開けば-609クラッシュせず更新できた。→`CAS集計/CAS集計 FY26_GBC_クライアント_件名別_final20261202_01.xlsx`(11月列入り、売上201,573,249/原価164,222,629/売総37,350,620、YTD売総375,026,855、10月はAP2 10,738,997/AP3 3,055,745に更新)。旧finalは CAS集計_old/20261202_ピボット更新前/ へ。Dropbox GM会毎月レポート/ にもコピー。山本さんへ送るのは本人(Teams)。Status: done

## 2026-12-15 CAS売総12月 現時点スナップショット
- cas_download経由でCSV取得(計上済のみ29件, スプリット未適用)。売上3,776.6万/原価3,958.8万/売総 -182.2万。AP1 -361.3万, AP2 95.2万, AP3 2.1万, BD 17.8万, SP2 64.0万。
- 保存先: scratchpad/cas/CAS_2026-12_snapshot.csv。本番ファイル・state未更新。Status: done

## 2026-12-16 KATE H10-2611014914 調査
- 11月 売総4,164,527(原価1,237,604のみ)がRaw YTDに反映済。12/07に原価を9,288,018へ再計上→12月 -4,025,207。2か月計139,320。Status: done

## 2026-12-16 KATE SF見込の確認
- SF親案件 a1hGA00000A0GZT「2025【Kanebo】KATEアジア展開」(AP1, C)。11月 設定売総10万/12月20万(月別ID a1hfP000009wLyK / a1hfP000009wLyL)。CAS H10-2611014914との対応は推定。URL提示済。Status: done
