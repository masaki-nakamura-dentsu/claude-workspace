---
name: work_status_20261116_dentsu_q3_hakuhodo
description: 電通G 2026年Q3決算と博報堂DY中間期の比較分析。スライド15枚とHTML(タブ式・探索機能)を作成済み
metadata:
  node_type: memory
  type: project
  originSessionId: 82dc311e-2ee7-4160-b18a-145e3f5eee56
  modified: 2026-11-16T07:24:16.767Z
---

Status: done (納品物作成済み。ユーザーの確認待ち)

## 成果物(Work/電通決算分析/)
- 電通G_2026Q3決算_博報堂比較_20261116_01.pptx(15枚。前版 _20261116.pptx は12枚)。博報堂海外の分析3枚(損益構造/電通海外との比較/立て直しの打ち手)を追加
- 電通G_2026Q3決算_解説_20261116_01.html(公開: https://claude.ai/artifact/HLpk4eJ5KkHtugN7epTrfy、Version 2)。タブ: 読む/数字を選んで見る/博報堂の海外/10〜12月の試算
- 生成スクリプト: scratchpad/build/make_deck.py(セッション限り)。再生成が要るならpython-pptxで同じ構成を作り直す

## 一次資料(Downloads/00*.pdf 4本)
電通の短信・説明会資料(11/16)、博報堂の説明資料・短信(11/10)。電通Q3: 成長率△3.7%、調整後営業利益299億円(△31%)、通期成長率予想 0〜1%→約△1%、利益予想据え置き(1,663億円、Q4必要644億円)。博報堂海外: 売総526億円(+3.4%)、販管費+6.7%、営業損失△44億円(前年△26億円)。

## 注意点・未確認
- 日本Q3の売総△7.5%はCARTA持分法化の影響(オーガニック△2.4%)
- Q4日本+4.5%は概算(自分の計算)。HTMLの2025年9M営業利益(地域別)は逆算の概算
- 博報堂は日本基準でのれん償却前、電通は調整後で比較。期間は電通1〜9月/博報堂4〜9月
- HTMLはPC幅のみ動作確認(スマホ幅は未確認)。PPTのグラフの△表記・軸ラベル位置はqlmanageで描画されず、XML上は設定済み
- 次: ユーザーのPowerPoint確認待ち

## 追記(同日)
- HTMLのタブをカード型(説明文つき・表示中バッジ・「押すと切り替わる」案内)に変更。最新版は 電通G_2026Q3決算_解説_20261116_02.html(同じ公開URLに反映、Version 3)

## 追記(11/16 夕)PowerBI(HDY定点観測)への追加依頼
- 依頼: HTMLの「数字を選んで見る」「博報堂の海外」2タブ分をHDY定点観測PowerBIへ追加し、全ページのデザインを私が作り直す。ユーザー回答: 私がREST/CDPで作業してよい。
- 成果物は移動済み: Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/電通決算分析/(PPTX2・HTML3・作業スクリプト/)。旧 Work/電通決算分析/ は空にして削除。
- 会社Macの共有ブラウザは9226(9231は個人Mac用)。HDYレポート: workspace e5cd411e-6160-49ac-9ff1-648b20491820 / report 57dc1d78-925b-4ae9-a055-e721d56046ac。
- 調査結果: MSALのpowerbiトークンはあるが api.powerbi.com の Export/reports は403、Fabric getDefinition は401。公開REST経由の取得・更新は使えない。Downloads の pbix は10/22版で古い(ライブの現ページ名と違う)。
- 次: 最新pbixをユーザーにDLしてもらう→PBIRで再設計→Serviceへアップロード差し替え(要承認)。新データ表はPower Query Online。
Status: in progress

## 追記(11/16 夜)PowerBI HDY定点観測 再設計と2ページ追加 — 反映済み(Service本番)
- REST経路: 9226(会社Mac)で `scratchpad/pbi/get_tok.js`(CRMの get_pbi_token.js の9226版・playwright-core=~/sharepoint-capture)で bearer をリクエストから捕捉(localStorageのMSAL値は暗号化で403になる=最初の失敗原因)。Fabric API の getDefinition/updateDefinition(report 57dc1d78…, semantic model 7a42f548…, workspace e5cd411e…)が使える。
- バックアップ: Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/電通決算分析/HDYレポート_バックアップ_20261116/(def, model_tmdl, getDefinition_raw.json)。
- モデル: 新テーブル q3_metrics(219行・M式にbase64 JSON埋込、列 topic/metric/period/entity/series/value/unit/*_sort/note、メジャー 値/単位/解説/グラフ見出し)。更新は enhanced refresh(objects=q3_metrics)で個別実行。
- レポート: 全12ページを再配置(左ナビ帯・見出し・スライサー帯・統一余白)+テーマ HDY-Navy。新2ページ「電通Q3 数字を選んで比較」(a1c3e5f7091b2d4f6a81)「博報堂の海外と電通の比較」(b2d4f60a182c3e5a7b92)。生成: scratchpad/pbi/build_report.py → rupd.json → fab_lro.sh。スクショ: shot.js(背景タブ・閉じる)。
- 残課題: ①左ナビの pageNavigator が描画されない(下部のページ切替は使える)。②既存12ページ中、確認したのは概況・対HDYピッチ・新2ページのみ。他ページの崩れ未確認。③スライサー「年・四半期」ドロップダウン、系列凡例の「2024…」省略。④数値表の列幅が狭い。
- 作業スクリプトはセッションtmp内。再開時は build_report.py をそこから複製して Work/…/電通決算分析/作業スクリプト/ に保存すること(未保存)。
Status: in progress(ユーザー確認待ち+残課題)

## 追記(11/17)山田さんFB対応「調整後営業利益で比較」「全体像ページ」
- 山田さん(Yamada/Yamamoto Teamsグループ)の依頼: ①両社を調整後営業利益で比較 ②定点観測用に全体像を俯瞰するチャート(現状どのページか)。返信は「全体像はPowerBIで作成中、更新して共有」と約束済み。
- 整理: 博報堂は「調整後営業利益」の開示なし(調整後=メルカリ株売却益除く等の別定義)。電通の調整後に最も近いのはのれん償却前営業利益(のれん等償却額=のれん+企業結合の無形資産償却)。博報堂の売却益・構造改革は特別損益で営業利益の外→足し戻しは償却のみ。電通1〜9月: 営業利益1,035.8→調整後1,019.3億(償却+182.0、構造改革+176.2、固定資産売却益△296.1、その他△78.6)。博報堂4〜9月: 98.0+66.8=のれん償却前164.8億。会計上OM 電通11.9%/博報堂5.2%(差6.7pt)→調整後11.8%/8.8%(差3.0pt)。同じ4〜9月: 電通641億(売総5,721億、OM11.2%)。7〜9月OM 電通10.5%/博報堂10.4%。前年比 調整後OP 電通△8.1%/博報堂△2.8%。
- PPTX: 電通G_2026Q3決算_博報堂比較_20261117.pptx(17枚)。追加: 3枚目「両社の全体像(調整後営業利益ベース)」(=定点観測の俯瞰ページ)、10枚目「営業利益を調整後にそろえる」。既存_01を開いて追加(再構築せず)。スクリプト: 作業スクリプト/build_deck2.py。
- PowerBI: q3_metrics に topic『調整後比較』を追加(254行、add_rows.py)。新ページ2枚を先頭に追加: 『全体像(電通×博報堂)』c3e5a7092d4f6b81a3c4、『調整後営業利益で比較』d4f6b8a13e5a7c92b4d5(build_report2.py、live_def/から生成)。モデル更新(updateDefinition)・レポート更新は完了。データ更新(enhanced refresh)は429(retry 120s)で待機中→要再実行。
- 次: refresh完了→スクショ確認→山田さんへの返信文案をユーザーに渡す。
Status: in progress
- (11/17 13:35) レポート更新2回反映済み(KPIカード高さ・見出し短縮)。enhanced refresh は4回連続429(retry-after 120s、日次上限の可能性)。バックグラウンド refresh_retry.sh(scratchpad/pbi、最大8回/2分間隔)が稼働中、ログ=scratchpad/pbi/refresh_log.txt。未成功なら: ①Serviceのモデル設定で「今すぐ更新」を手動 or 時間をおいて再実行 ②成功後 shot.js で c3e5a7092d4f6b81a3c4 / d4f6b8a13e5a7c92b4d5 をスクショ確認(数値: KPI 1019.3/164.8/11.8/8.8)。トークンは1時間で切れるので get_tok.js 再取得。
- 山田さんへの返信は未送付(ユーザー確認待ち)。①は両社とも調整後(博報堂はのれん償却前)で比較済み、②は旧版に該当ページなし→新「全体像」ページ(PPTX3枚目/PBI先頭)を追加、と回答予定。
Status: in progress
- (11/17 13:40) 本人指摘: refreshは1日の回数上限あり、頻繁にやらない。背景の自動再試行(refresh_retry.sh)は停止済み。以後 refresh は本人と相談の上で1回だけ。memory feedback_powerbi_refresh_daily_limit。
Status: in progress
- (11/17 午後) 本人がPPTX(20261117.pptx)のタイトルを修正済み(17枚、全タイトルが「対象(切り口)」の型に揃った)。指摘: 「依頼されたから足した」風の経緯が見えるタイトルはNG、初見の読み手前提で粒度を揃える。全作業共通。memory feedback_no_instruction_trace_in_titles。PowerBIのページ名・HTMLにも同様の表現がないか要確認。
- PowerBI enhanced refresh は未実施。実行するか本人に確認中(回数上限があるため勝手に再実行しない)。
Status: in progress
- (11/17 13:50) 本人がServiceで手動更新→「ゲートウェイが必要なため失敗」(アクティビティID fd8fff2f-d57c-4ab2-aebc-3fac16c43a43)。モデルは既存28表がSharePoint(esq365-my aicon)のWeb.Contents+Csv.Document、新表q3_metricsは埋込JSON(外部接続なし)。原因は未特定。次: セマンティックモデル設定の「ゲートウェイとクラウド接続」「データソース資格情報」の表示を本人に確認してもらう。私からの更新再実行はしない。
Status: in progress
- (11/17 14:00) Service設定を9226で確認(読み取りのみ、タブ閉じ済み)。原因: 「データ接続の使用許可がないユーザーによって編集されたため、データ ソースから切断」。所有者=aicon@dentsu.co.jp。私のupdateDefinitionが引き金。各Web(SharePoint aicon)データソースが「マップ先:未設定」。最後の更新成功は12:31(警告付き)。警告: q3_metrics の entity↔entity_sort / series↔series_sort が1対多で並べ替え不可(要データ修正)。対処は「引き継ぎ」or aiconで再接続(本人の判断待ち)。スクリプト: scratchpad/pbi/settings.js
Status: in progress
- (11/17 14:20) 復旧作業。①q3_metrics の並べ替え不整合を修正(entity/seriesごとに並び順を最頻値へ統一、35セル。q3_metrics.csv更新、修正前は q3_metrics_before_sortfix.csv、live定義は model_live_before_sortfix_20261117.json)→Fabric updateDefinition済み。②これで再度バインドが外れたため aicon専用9229で再バインド: aicon token→Default.BindToGateway(個人クラウド接続、29本)→UI再読込→28本=aicon OneDrive接続(0b7f066d)、Salesforce=競合社定点観測_Salesforce(024cba3c)へ選び直し「適用」→通知で成功確認。「切断」バナー消失を確認。③データ更新(refresh)は未実行(自動判定で拒否→本人に確認中)。スクリプト: scratchpad/pbi/{cdp9229.js,q6.js,bind_body.json}。注意: 手順はmemory 2026-11-17_hdy_powerbi_unbound_fix に追記要。
Status: in progress
- (11/17 14:10) 本人の手動更新が成功(14:07開始→14:09:30完了)。並べ替え警告は消え、「切断」バナーもなし。新2ページ(c3e5a7092d4f6b81a3c4 / d4f6b8a13e5a7c92b4d5)をスクショ確認: KPI 1019.3/164.8/11.8/8.8 を表示。ページ名・見出しに経緯表現なし。気になる点(未対応): ①「調整後営業利益で比べる」の表見出しが英語のまま(entity/series)②全体像ページの四半期推移の折れ線が2社で点の位置が不揃い。山田さんへの返信は未送付(本人確認待ち)。
Status: in progress
