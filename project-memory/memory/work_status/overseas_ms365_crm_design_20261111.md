# 海外拠点向け「Salesforce相当」をMS365で構築する設計検討

## 2026-11-11T10:50
Status: in_progress
What: 依頼「海外拠点の業務内容を把握するためSalesforce同等機能をSharePoint/Power Automate/Power BI等で構築したい。設計を考えて」。memoryで既存資産(GBC案件+月別見込のSF構造、PA gotchas、利益スプリットPower Apps=Excelデータソース破損履歴、PBI-SF直結承諾済み、駐在員リスト)を確認。WebSearchでライセンス前提を確認(M365付帯=標準コネクタのみ/HTTP・Dataverse・カスタムコネクタはPremium、Dataverse for Teamsは新規環境作成が2026-11-15頃停止との情報(1次ソース未確認)、SharePointリスト3,000万件/ビューしきい値5,000)。設計案(案A=SharePointリスト+Power Apps+PA+PBI推奨 / 案B=Dataverse / 案C=Excel+Forms)と段階導入案をチャットで提示。
Next: 本人から ①拠点数・ユーザー数 ②拠点が同一テナントか(ゲスト招待要否) ③見たい問い(3〜5個) ④Power Apps Premium/Dataverseの利用可否 を確認 → 回答後に設計書(Word/PPTX/Artifact)化 or MVPのリスト定義(列・型・選択肢)作成。

## 2026-11-11T11:20
Status: in_progress
What: 追加質問「自分の登録案件の抽出と、担当案件を選んでの進捗報告は可能か。HTMLで説明して」。可能と回答。担当者(ユーザー型)列=User().Emailで抽出、案件選択→進捗報告リスト(子)へ追加+案件のフェーズ/確度/最終報告日を更新、Teams通知・7日未報告リマインド、PBIはRLS。触れるモックHTMLをArtifactで公開(https://claude.ai/artifact/8TuJg75ByvuDEvQ633CW5t、非公開)。注意点: 共同担当は複数選択列、編集制限は項目権限が必要(重い)、別テナントはゲスト可否、委任・インデックス要試験。
Next: 前回の4確認事項の回答待ち。

## 2026-11-11T11:50
Status: in_progress
What: 本人が設計OK。決定: サイト名DentsuCRM_GBC、aicon共有アカウントで運用、JCI報告と同一項目を1案件に持たせる、売上/利益は発生月ごとに記録。JCI列定義(build_import_csv.py RAW_COL/月別見込列)を確認し、案件(親)+月別見込(子)+進捗報告(子)の3リスト案と実装手順を回答。memory overseas_office_ms365_crm_design に決定事項を追記。
Next: 本人から実装着手の許可(サイト作成権限・REST経由の作成方法)と、売上/売総の定義・通貨換算の確認を得る。

## 2026-11-11T13:00
Status: in_progress(aiconログイン待ち)
What: 決定(売総=利益側/通貨は外貨+円貨可/円換算自動/JCI対象=JPターンアラウンド)を受け実装準備。aicon 9228ブラウザを起動したがSPセッション切れ(403)→画面に出して再ログイン依頼。JCI選択肢をchoices.json化、build_dentsucrm.js(check/site/lists/verify、冪等)を作成。本人指示で全メモ・データを `Work/GBC_戦略企画部/GBC_業管&経理関連/DentsuCRM_GBC/` に集約(README/scripts/メモ)。PA/PowerApps/PBIの低トークン構築を調査: pacはdotnet tool(npmなし)・canvas pack/unpackはdeprecated表記あり要確認。
Next: aiconログイン後に `check`→`site`→`lists`→`verify` を実行。

## 2026-11-11T13:30
Status: in_progress
What: aicon再ログイン後、CanUserCreateGroup=true。SPSiteManager/createでDentsuCRM_GBC(STS#3)を作成、REST(同一オリジンfetch+digest)で6リスト/約90列を作成(失敗0)。verifyで計算列の式追従を確認。中村さんの所有者追加はauto modeが権限付与として拒否→未実施(本人許可待ち)。スクリプト・README・メモは DentsuCRM_GBC フォルダに集約済み。
Next: 所有者追加の許可→フロー(採番/為替/最終報告日/リマインド)→Power Apps→Power BI。低トークン化: フローはリスト書式JSON/テンプレ、アプリはリスト自動生成+YAMLを検討(pacはdotnet tool、canvas pack/unpackは非推奨表記で要確認)。

## 2026-11-11T14:00
Status: in_progress
What: 本人が「私をサイト所有者に追加して/構築進めて」と明示許可 → REST(ensureuser+sitegroups(3)/users)で中村さんを「DentsuCRM_GBC 所有者」グループに追加(201)。メンバー=aicon+中村さんで確認済み。
Next: フロー(案件ID採番/為替補完/最終報告日更新/未報告リマインド)の作成方法を決める(Power Automate UIはGUI操作のため着手前に許可。代替=リスト書式JSON・Power Apps側で採番)。

## 2026-11-11T15:00
Status: in_progress
What: 本人「進めて」→ aicon 9228のPower Automate(make.powerautomate.com, 環境Default-fccbe2bf…)で「記述して作成する」(Copilot)により案件ID採番フローの下書きを生成(トリガー=項目が作成されたとき/案件、アクション=変数初期化+項目の更新)。未保存のまま9228の flows/new タブに開いている。
知見: (1)PAに padLeft は無い→ right(concat('000000',string(ID)),6) を使う (2)新デザイナーのコードビューは read-only(編集不可) (3)式の入れ方=フィールドclick→'/'入力→「式を挿入する」→keyboard.insertText→「追加」を**同一スクリプト内**で実行(スクリプトが終わるとポップアップが閉じ、式が文字列としてフィールドに入る) (4)項目の更新のTitleは triggerOutputs()?['body/Title'] を式で入れ済み(下書き上) (5)詳細パラメーター全表示で50項目出る(空は更新しない想定だが要テスト)。案件IDは現状プレーン文字列が入った状態→式に直す必要あり。
Next: 下書きを破棄/再作成→案件IDに正しい式→保存→テスト(案件1件作成)。次いで最終報告日更新・為替補完・リマインド。代替案=Update itemが重いなら「SharePointにHTTP要求を送信」(標準コネクタ)でDealIDのみPATCH。

## 2026-11-11T16:00
Status: in_progress
What: PA画面操作をやめ、aiconのFlow API(bearer)でフロー4本を直接作成・テスト。①採番(D-000123, substring+sub+lengthで0埋め。**right()はPAに無い**=15:00メモ訂正) ②最終報告日更新 ③為替補完(YMは日付のみ文字列なので filter は lt YM+1日) ④未報告リマインド(Stopped、メール、aicon宛テストOK)。①〜③テストOK後データ削除。また列内部名が日本語エンコードだったため空の6リストをASCII内部名で再作成(GUID変更)。成果物は DentsuCRM_GBC/scripts(make_flows_api.py等)・README。
Next: Power Apps(担当案件抽出→進捗報告)→Power BI。リマインド開始時期はJCIデータ投入後に本人判断。

## 2026-11-11T16:40
Status: in_progress
What: 本人「入力画面進めて」→ Power Apps自動生成の道具が無い(pac/dotnet無し・npm不可)ため、本人選択でSharePoint標準版を実装(setup_views_forms.js): ビュー(自分の担当案件/要報告/自分の報告)、フォーム整形、進捗報告ボタン列。画面での見た目確認は未実施(本人が試す)。
Next: 本人の試用フィードバック→Power Apps(案件選択→進捗報告)→Power BI。

## 2026-11-11T17:00
Status: in_progress(Power Apps生成方法の調査完了、着手前)
What: 本人「Power Appsを先に。部品生成をトークン節約で研究して」。調査結果: ①pa.yamlは読み取り専用/pac canvas pack・unpackはdeprecated→msapp手作りは不可 ②**公式「Canvas Authoring MCP」(microsoft/power-platform-skills の canvas-apps プラグイン、NuGet Microsoft.PowerApps.CanvasAuthoring.McpServer 1.1.29)**が本命。Studioで保存済みの空アプリ+共同編集ON+Studioタブ常時開きが前提、.NET 10 SDK必須、Claudeが.pa.yamlを生成→MCPで検証→Studioへ同期。③この会社Macのネット疎通: github.com/www.nuget.org/globalcdn/dotnetcli.azureedge.net=OK、api.nuget.org/registry.npmjs.org/builds.dotnet.microsoft.com/raw.githubusercontent.com=タイムアウト(api.nuget.orgが塞がれているためdnx既定ソースは不可→手動DLしてローカルNuGetフィード化が必要)。dotnet/pac/brew未導入。
Next: (1)~/.dotnetへ.NET10 SDKをdotnetcli.azureedge.net経由で導入 (2)MCPパッケージ(tools/any/any=DotnetTool、RID別依存あり)と依存をwww.nuget.org/api/v2/package/<id>/<ver>で手動DL→ローカルフィード (3)github.com/microsoft/power-platform-skills をclone(skills/参照) (4)aicon 9228のmake.powerapps.comで空キャンバスアプリ作成・保存・共同編集ON(GUI操作=着手前に本人許可) (5)claude mcp add で登録→生成。画面(案件一覧/新規・編集/進捗報告)はSharePoint 6リスト接続。代替=個人Mac(ネット制限なし想定)で実施。

## 2026-11-11T17:30
Status: in_progress
What: Power Apps生成の準備完了。.NET10 SDK(~/.dotnet)、Canvas Authoring MCP 1.1.29(www.nuget.orgから手動DL→ローカルフィード→dotnet tool、起動確認OK)、power-platform-skills clone(~/dentsucrm_pa)、`claude mcp add canvas-authoring`登録。メモ: dotnetcli.azureedge.netはHTTP/2が不安定→--http1.1。MCPはRID別パッケージ(osx-arm64)が本体。README追記済み。
Next: (4)aicon 9228のmake.powerapps.comで空キャンバスアプリ作成・保存・共同編集ON(GUI操作=本人許可要)→studio URLで connect→pa.yaml生成。MCP有効化にはセッション再起動(/clear不可、再起動 or /mcp)が必要かも。

## 2026-11-11T18:00
Status: in_progress(Studio準備完了→MCP接続は要セッション再起動)
What: aicon 9228で空キャンバス(タブレット)作成→「DentsuCRM_GBC」で保存→設定>更新>コオーサリングON(保存して更新ダイアログで「更新」)。Studioタブは9228に開いたまま(常駐必須)。Studio URL: https://make.powerapps.com/e/Default-fccbe2bf-88de-49c4-af92-1e9500cb29a4/canvas?action=edit&form-factor=tablet&app-id=%2Fproviders%2FMicrosoft.PowerApps%2Fapps%2F44892df7-1d14-4c11-a5f2-21b428df1106 (appId 44892df7-1d14-4c11-a5f2-21b428df1106)。新規作成の直URL(canvas/?action=new)は404、作成ページ→「白紙から作成」→タブレットで入る。Studioは iframe(authoring.*.powerapps.com/embed)内。コオーサリングのトグルはforce clickだと効かず通常clickで確認ダイアログ→更新。
Next: canvas-authoring MCPがこのセッションに未ロード(/clear では読まれない)→Claude Code再起動して「work_status最新を読んでcanvas-authoringでconnect(上記URL)→案件一覧/進捗報告画面を生成」と指示。

## 2026-11-11T19:00
Status: in_progress(画面v1生成・保存済み、実データ試験待ち)
What: canvas-authoring MCP接続。MCPは中村さん認証(403)→aiconで入れないためStudioの共有で中村さんをアプリ共同所有者に追加(本人選択)→connect成功。データソース追加はMCPに無くStudio「データ」ペインから(SharePoint既存aicon接続→サイトURL→6リスト選択)。pa.yamlを作成→compile(エラー0、委任警告のみ)→2画面を生成: Screen1=マイ案件一覧(検索・自分/全件/要報告フィルタ・最終報告経過日・「進捗を報告」)、ReportScreen=進捗報告(状況/フェーズ/確度/報告日/コメント必須/次アクション/期日・登録でPatch進捗報告+案件更新・過去報告履歴)。再読込時にSharePoint接続の同意画面が出て「許可」(aiconの接続・アプリ用)。YAMLは DentsuCRM_GBC/powerapps_yaml/ に保存。作業ディレクトリ ~/dentsucrm_pa/app。
知見: YAMLで'...'の引用は先頭に=を含める(='...'だとエラー) / Studioのdata追加はiframe内、通常clickで確認ダイアログ→ボタン / 再読込で同意画面。
Next: 案件にテストデータ1件入れて実機(プレビューF5)で一覧→報告登録を試験(DealOwner/Deal lookup/選択肢Patch)→公開→Teams/Power BI。7日未報告リマインドはJCIデータ投入後。

## 2026-11-11T19:30
Status: in_progress(テスト案件投入済み、アプリ実機試験待ち)
What: REST(aicon 9228・同一オリジンfetch+digest)で案件にテスト1件作成(ID=4、「【テスト】サンプル案件(削除可)」、担当=中村正樹、Singapore、仕掛中/未受注、確度B、順調、JP Turnaround)。フロー①で案件ID D-000004が約20秒で自動採番されたことを確認。最終報告日は未報告(null)。削除は試験完了後に本人確認のうえ。
Next: Studioのプレビュー(F5)で一覧にD-000004が出る→「進捗を報告」→登録→進捗報告リスト追加+案件のフェーズ/確度更新+最終報告日(フロー②)が入るかを試験。→公開→Teams/Power BI。

## 2026-11-11T20:00
Status: in_progress(アプリ実機試験OK、公開待ち)
What: canvas-authoring MCP接続OK(中村さん認証)。9228のStudioをCDP(playwright, ~/sharepoint-capture/node_modules)で操作しプレビュー(F5)を試験。①一覧: 「自分の担当案件」は0件=プレビュー実行者がaicon(User().Email=aicon@…)でテスト案件の担当が中村さんのため(式は正常、DealOwner.Emailはmasaki.nakamura@…と確認)。「全案件」でD-000004表示OK ②進捗報告画面→コメント/次アクション入力→「報告を登録する」→「進捗報告を登録しました」 ③SP確認: 進捗報告に1件(ID2、Deal=4、PhaseAfter/ProbAfter、報告者あり)追加、案件のProgressStatus/LastReportDate(11/11)/NextAction/NextDue更新OK。デバッグ表示は戻し済み。
Next: 担当=中村さんでの「自分の担当案件」表示は本人がアプリを開いて確認(または公開後)。公開→Teams/Power BI。テスト案件D-000004と進捗報告ID2の削除は本人確認のうえ。

## 2026-11-11T20:20
Status: in_progress(アプリ公開済み)
What: 本人指示でStudio(9228)から公開実行(2026/11/11 15:07 'Start publishing')。完了通知を確認。確認URL: https://apps.powerapps.com/play/e/Default-fccbe2bf-88de-49c4-af92-1e9500cb29a4/a/44892df7-1d14-4c11-a5f2-21b428df1106
Next: 中村さん本人で開いて「自分の担当案件」にD-000004が出るか確認→Teams/Power BI。

## 2026-11-11T21:00
Status: in_progress(アプリv2公開操作済み、月別見込追加は未検証)
What: 本人フィードバック(SFと不一致/案件全体を見たい/新規登録は?)を受け、SF項目リスト(案件名・フェーズ・確度・部署・責任者・社内担当者・クライアント・地域・完了日予定・市場・事業区分・案件概要・外貨売上/売総・月別見込・外貨・ピッチ各項目・競合/獲得・BDコメント・勝因敗因・その他・報告[報告日/内容/次のアクション/期日])に合わせて再設計。①SP案件に列追加: ExpectedEnd/ItemDetails/TeamMembers(複数ユーザー)/GroupTO/GroupRev ②アプリ: ReportScreen廃止→DealScreen(タブ=基本情報/ピッチ・競合/月別見込/報告、新規・編集兼用、保存ボタン)。一覧は「＋新規案件」・カードクリックで詳細・「報告を追加」。進捗の状況は画面から削除(列は残置、フロー②のcoalesceで無害)。生成=~/dentsucrm_pa/gen/gen_deal_screen.py(出力 ~/dentsucrm_pa/app/DealScreen.pa.yaml、DealScreenはcompileでStudioへ反映)。③試験(Studioプレビュー): 3タブ表示OK、保存(部署/GroupTO/案件概要)SP反映OK・空の日付/選択は空のまま、報告タブOK。月別見込「追加」は通貨ComboBoxのスクリプト操作が出来ず未検証。④新列追加後はStudioデータペイン「案件」…→最新の情報に更新が必要だった。社内担当者(TeamMembers)はアプリでは表示のみ(編集はSP側。Office365Usersコネクタ未追加)。
Next: 本人が実機で月別見込追加・新規案件登録を確認→不具合修正。SF項目のうち「進捗の状況」列の削除可否、社内担当者の編集対応、クライアントマスタ投入。

## 2026-11-11T16:40(会社Mac 実時刻)
Status: in_progress(v2.1公開済み、公開版での選択肢表示は本人確認待ち)
What: 本人「月別見込追加・新規登録OK、選択肢が出ない」。原因=Classic ComboBoxが公開版で項目名が空(DOM上Items15件・ラベル空)。ModernCombobox+固定リテラルItemsに変更→compile OK→公開(16:30)。進捗の状況列(案件.ProgressStatus)削除+フロー②修正。クライアントマスタ1,028社投入(JCIマッピング表由来)。データ行制限2000、colClients。公開版の接続同意「許可」はauto modeに拒否→本人操作待ち。Studio誤クリックで15:53に1回余分に公開(中身は同じ系統)。
Next: 本人が公開版を開き同意「許可」→新規案件で選択肢表示を確認。社内担当者の編集=Office365Usersコネクタ追加(GUI+同意)が必要。

## 2026-11-11(会社Mac 続き)
Status: in_progress(v2.2をStudioへ反映済み・未公開、実機確認待ち)
What: 本人指摘(部署名/担当駐在員名は不要、社内担当者名の入力枠なし、事業区分に選択肢、JCI同様に提供サービスから自動、月別見込は「通貨」等の入力項目名が分からない)に対応。gen_deal_screen.pyを修正→compile(エラー0)→Studio反映。①部署名・担当駐在員名を削除 ②社内担当者=ModernCombobox(Choices(案件.TeamMembers)、Office365Usersコネクタ不要の想定)で複数選択編集 ③事業区分=8区分の複数選択、提供サービス選択に連動して自動入力(JCI BUSINESS_CATEGORY_RULES準拠、保存はセミコロン区切りテキストでSP列は変更なし) ④月別見込の追加行に「月/確度(必須)/通貨(必須)/売上/売総利益/備考」ラベルを追加。メモ: 「通過」=通貨の誤記と解釈。
Next: Studioプレビューか公開後に社内担当者の検索候補が出るか確認(出なければOffice365Users追加)→公開。

## 2026-11-11T16:45(会社Mac 実時刻)
Status: in_progress(v2.2公開済み、実機確認待ち)
What: 本人指示でStudio(9228)から公開(16:44開始、本人が完了を確認)。部署名/駐在員名削除・社内担当者名(Choices(案件.TeamMembers)コンボ)・事業区分8区分(提供サービス連動で自動)・月別見込ラベル追加を反映。
Next: 本人が公開版で社内担当者の候補が出るか・事業区分の自動入力・月別見込ラベルを確認。担当者候補が出なければOffice365Users追加(要許可)。

## 2026-11-11T17:00(会社Mac 続き)
Status: in_progress(v2.3をStudioへ反映済み・未公開)
What: v2.2は本人確認「上手く動いている」。追加指示=社内担当者は拠点側の担当者なので自由記入、事業区分は提供サービス連動をやめて普通の選択肢に。①案件にText列TeamText(社内担当者名(拠点側・自由記入))をREST追加(build_dentsucrm.jsのDeals定義にも追記) ②Studioデータペインで案件を最新の情報に更新(Studioタブは閉じていたので9228で開き直し、常駐) ③アプリ: 社内担当者名=テキスト入力(TeamText)、事業区分=8区分の複数選択(自動連動なし)→compile エラー0。TeamMembers(UserMulti)列はSPに残置・アプリ未使用。v2.2公開は16:44:46成功。
Next: 本人の公開許可→公開→確認。

## 2026-11-11T17:10(会社Mac)
Status: in_progress(v2.3公開操作済み、完了通知待ち)
What: 本人許可でv2.3を公開操作(Studio 9228)。完了はStudioの通知(ベル)で確認。Studioタブは9228に開いたまま。
Next: 公開版で社内担当者名(自由記入)・事業区分(手選択)を本人確認。残: クライアントマスタ運用、Power BI、7日未報告リマインド開始時期、テスト案件(D-000004/005)削除。

## 2026-11-11T17:30(会社Mac)
Status: in_progress(v2.3公開済み・本人「おおよそOK」、Power BI手順書作成)
What: 本人「おおよそOK、他の部分も進めて」。Power BIは本人作業方針(feedback_token_conscious_powerbi)のためブラウザ操作せず、DentsuCRM_GBC/メモ/PowerBI構築手順_20261111.md を作成(SharePointリスト接続M、整形、リレーション、カレンダー、DAXメジュー8本、4ページ構成、RLS、公開)。フェーズ実値に合わせ「完了/削除」除外のDAXに修正。
Next: 本人判断=①Power BI作成場所(Desktop有無)・RLS要否 ②7日未報告リマインド開始時期(JCI投入後) ③テスト案件D-000004/005削除 ④確度加重の重み。社内担当者名の自由記入は公開版で確認済みなら完了。

## 2026-11-11T18:00(会社Mac)
Status: in_progress(JCI投入済み・PBIモデル完成、レポート/RLS/為替が残)
What: 本人「PBIもトークン節約で作業して/RLS必要/確度の重みは不要(削除)/今のJCIデータ投入/テスト案件削除/私も管理者に」。
①テスト案件D-000004(+進捗報告・月別見込)削除。D-000005(Title='Test')が残存→要削除。
②JCI(11月依頼用20261027 xlsm A__既存の28件)を案件28+月別見込21件(売総=GrossProfit,確度B,発生月=結果判明日月)で投入。scripts/extract_jci.py→data/jci_20261027.json→scripts/import_jci.js(cleanup|dry|run, 冪等=SfRecordId)。月別見込なし7件は売総空欄。クライアント未登録1件(Speakeasy Labs)は備考へ。担当者(DealOwner)は空(駐在員名のみ)。
③PBI: aicon 9228から get_pbi_token.js でbearer取得(画面操作なし)→REST。ワークスペース「DentsuCRM_GBC」(id e1afe62d-b143-480d-add1-31ee0e8aa454、Pro)作成、中村さんをAdmin追加済み。Fabric API(updateDefinition, TMSL)でセマンティックモデル DentsuCRM_GBC_Model(id 509a4d47-646b-4076-a4b9-3352e232094f)を作成: 案件/月別見込/進捗報告/クライアント/カレンダー+リレーション+メジャー+RLSロール(担当者のみ=DealOwnerメール一致/全件)。生成=scripts/pbi/model_v1.py。資格情報はSettings画面でOAuth2/Organizationalを選び「サインイン」(selectOption、スクリプト操作)で設定→更新Completed、DAX検証OK(executeQueriesで確認)。SharePointコネクタの列名は内部名(ASCII)。DealOwnerは[Title][EMail]の入れ子。Pythonのurllibは証明書エラー→curl経由(pbi/fabric.py)。
知見: DAXで日本語テーブル名は'案件'の引用必須。トークン約145kで本人が節約を懸念。
Next: (1)D-000005削除 (2)為替マスタ未登録→月別見込19行が円換算0。frankfurter等は到達不可(会社Mac)。レート出典を本人に確認 or 参考値投入 (3)レポート(PBIR)をFabric APIで作成(ページ: 全体/拠点・案件/進捗/データ品質) (4)RLSメンバー割当(担当者のみ=拠点担当者、全件=本人・戦略企画部) (5)スケジュール更新設定 (6)README・メモ更新。確度加重のDAXは手順書から削除済みの扱い(モデルには無し)。

## 2026-11-12(会社Mac)
Status: in_progress(為替レート取得方法判明、aicon 9228のPBIログイン切れで停止)
What: 為替の出典=本人「MUFG kawase.html、APIで自動取得できるならそれも可」。kawase.htmlのレートはJS `https://www.bk.mufg.jp/gdocs/kinri/kinri_data_utf8.js`(キー G{通貨コード}TTMZ=仲値、G001DATE=更新日時)から会社Macのcurlで取得可(HTML本体は"----"でJS描画)。2026/11/11 10:25のTTM: EUR177.36 CNY23.79 HKD20.25 INR1.71 THB4.72 IDR0.89/100(→0.0089) USD158.87。**PHPは"----"(未確定)、VND・TWDはMUFG主表に無し**(TWDは参考相場ページ=PDF/別ページ、VNDは無し)。JCIの通貨内訳: THB8 IDR4 INR3 VND2 CNY2 TWD2 EUR2 HKD1 PHP1。9228(aicon-bot)が停止していたため画面外で再起動したが、PBIがMicrosoftログイン画面へ遷移(セッション切れ)→get_pbi_token.js失敗。aiconは手動ログインが原則。
Next: 本人が9228(aicon)でapp.powerbi.comにログイン→トークン取得→(1)D-000005削除 (2)FxRates投入(RateMonth=2026-01-01基準、RateType='MUFG TTM 2026/11/11') (3)月別見込19行の為替・円換算反映確認。PHP/VND/TWDの出典は本人に確認。

## 2026-11-12(会社Mac 続き)
Status: in_progress(為替マスタ投入済み、PHP/VND/TWD未)
What: 本人がaiconでPBIログイン→トークン取得OK。①D-000005削除 ②為替マスタ(SP「為替マスタ」)にMUFG TTM(2026/11/11 10:25)を10通貨投入(USD GBP EUR IDR THB HKD INR CNY KRW SGD、RateMonth=2026-01-01、RateType='MUFG TTM …')。scripts/import_fx.js、レートJSON取得は kinri_data_utf8.js(scratchpad mufg_ttm.json)。③月別見込の非JPY19行を再保存→フロー②で為替レート反映→PBIモデル更新→円換算OK(INR/THB/CNY/HKD/EUR)。未反映=PHP1・VND2・TWD1行(レート未登録)。要確認: EUR 2行の売総合計が15.9億円(=約894万EUR)で桁が大きい→JCI元データの単位(円/現地通貨)要確認。9228ウィンドウは画面外へ戻し済み。
Next: PHP/VND/TWDの出典を本人確認→投入。レポート(PBIR, Fabric API)作成→RLSメンバー割当→スケジュール更新。月次でMUFGレートを更新する運用(自動化するか本人確認)。

## 2026-11-12(会社Mac 続き2)
Status: in_progress(レポート作成・為替完了、RLSメンバー割当のみ手動待ち)
What: ①PHP/VND/TWDを ExchangeRate-API(open.er-api.com, 2026/11/11)で投入(PHP2.5191 TWD4.8115 VND0.00619、MUFGと近似=USD/EURで確認)→月別見込再保存→為替未設定0。月次更新は open.er-api.com(認証不要)が使える。②EUR怪しい案件=JTI Global CXM(JTI、横野、EUR 8,700,000、結果判明2026-12-31)が主因(約15.4億円)。JTI Italy Ploom(EUR250,000)は妥当。JCI元の単位要確認。VNDのトヨタBX 3.893億VND(≒2,410万円)も要確認。③レポート DentsuCRM_GBC_Report(id d2b9f319-6b95-45a5-9de8-ecafb46be05d、PBIR 4ページ: 全体サマリー/拠点別/進捗報告の状況/データ品質、スライサー+カード+グラフ)をFabric APIで作成、生成=scripts/pbi/report_v1.py。9228で開き12ビジュアル・エラー0を確認。④スケジュール更新=毎日7:00/13:00(Tokyo)・失敗時メール、手動更新Completed。⑤RLSメンバーは更新API/TMSLでは保持されない(Pro)→Service画面の「セキュリティ」で手動(全件=本人/戦略企画部、担当者のみ=拠点担当者)。
Next: 本人がセキュリティ画面でメンバー割当(または許可を得てGUI操作)。JCI元のEUR/VND単位確認→JTI Global CXMの修正。README・手順書へ反映、月次為替更新の自動化要否。

## 2026-11-12(会社Mac 続き3)
Status: in_progress(Power Apps 一覧に国/フェーズ絞り込みを追加、Studio反映済み・未公開)
What: 本人指示「全件表示で国・フェーズで選んでフィルター」。Screen1.pa.yamlにlstCountry(Classic DropDown, 市場リスト76-1+「すべての国」)とlstPhase(フェーズ5+「すべてのフェーズ」)を追加、lstGalleryのFilterに国(Office一致 or Markets含む)・フェーズ条件を追加。レイアウト再配置(検索300/表示切替220/国190/フェーズ250/件数120)。compile エラー0(委任警告のみ)。注意: 9228再起動でStudioタブが消えていたので開き直し(MCPのcompileはStudioタブ開き+共同編集が前提、無いとデータソース未認識で大量エラー)。Studioタブは9228に開いたまま。
Next: 本人の公開許可→公開→公開版で国/フェーズ絞り込みを確認。

## 2026-11-12(会社Mac 続き4)
Status: in_progress(国/フェーズ絞り込みを公開済み、公開版の確認待ち)
What: 本人許可で公開(Studio 9228、「Publish successful」確認)。**今後は修正後に自動公開してよい**(memory feedback_powerapps_auto_publish)。公開操作=iframe内「公開 (Ctrl+Shift+P)」→「このバージョンの公開」。
Next: 本人が公開版で国/フェーズ絞り込みを確認。残: RLSメンバー割当(手動)、JTI Global CXM EUR870万の元データ確認、レポートの見た目調整。

## 2026-11-12(会社Mac 続き5)
Status: in_progress(PBIレポート見た目調整を反映、RLS割当・JTI EUR確認が残)
What: scripts/pbi/report_v2.py(updateDefinitionでレポート更新)。スライサーを地域→国(拠点・国)に変更しプルダウン複数選択(JPターンアラウンドはチェックボックス維持)、確度A売総利益カード削除、地域別グラフ→国別、クライアント別は売総利益の大きい順、新ページ「全案件一覧」(スライサー11種+全案件テーブル)追加。9228で表示確認(エラー0)。トークンは NODE_PATH=/Users/d14461/sharepoint-capture/node_modules node get_pbi_token.js <file>。
Next: 本人が見た目確認。RLSメンバー割当(手動)、JTI Global CXM EUR870万の元データ確認。

## 2026-11-12(会社Mac 続き6)
Status: in_progress(レポート調整2回目反映済み)
What: report_v2.py再適用。スライサーのタイトル二重を解消(コンテナタイトル廃止、スライサー見出しのみ)。「拠点・国」列は案件で全件空欄(JCI投入時に未設定)だったため、「国」は 市場(Markets)列を表示名「国」で使用に変更→国別グラフが国ごとに分離。全案件一覧は列幅指定+折返しで1画面に収めた。注意: 国別トップのOthers=JTI Global CXM(EUR870万、約15億円)で元データ単位が未確認。
Next: JTI EUR確認、RLSメンバー割当。

## 2026-11-12(会社Mac 続き7)
Status: in_progress(岩田さんへの共有: RLS割当のみ未完)
What: 本人許可(全部進める)で岩田正樹さん(iwata.masaki@dentsu.co.jp、閲覧・操作確認のみ)へ共有。①PBIワークスペース DentsuCRM_GBC にViewer追加済み(REST) ②Power Apps DentsuCRM_GBC(app id 44892df7-1d14-4c11-a5f2-21b428df1106)をCanView共有済み(api.powerapps.com modifyPermissions、通知なし。トークンは9228のmake.powerapps.comから捕捉) ③SharePointサイトDentsuCRM_GBC「メンバー」グループ(id5)に追加済み ④RLS「全件」ロールへの割当は、セキュリティ画面のメール検索が応答せず自動化失敗(1回だけ追加成功したが保存前に落ちた)→未完。レポート見た目修正(report_v2.py)は反映済み。
Next: 本人がPBI「DentsuCRM_GBC_Model」…→セキュリティ→全件に iwata.masaki@dentsu.co.jp を追加→保存。岩田さんへ案内連絡。

## 2026-11-12(会社Mac 続き8)
Status: in_progress(岩田さんへのTeams下書き提示、RLS割当・JTI EUR確認は未着手)
What: 岩田さん宛てTeams依頼文を作成(メール案から変更)。PBIレポートURL=groups/e1afe62d.../reports/d2b9f319...、PowerApps=apps.powerapps.com/play/44892df7...(環境ID無し)。RLS「全件」未割当だとレポートが空になる旨を注意。
Next: 本人がRLS全件に岩田さん追加→送信。JTI Global CXM EUR870万の元xlsm単位確認、Power Apps公開版の絞り込み確認結果への対応。

## 2026-11-12(会社Mac 続き9)
Status: in_progress(RLS割当は本人が実施済み、岩田さんへTeams送信と残タスク)
What: RLS=Row-Level Securityの説明と画面手順を案内。本人がRLS「全件」へ岩田さん追加を実施(Claude側ではメンバー反映を未確認)。
Next: 岩田さんへTeams送信。JTI Global CXM EUR870万の元xlsm単位確認、Power Apps公開版の絞り込み確認結果への対応。

## 2026-11-12(会社Mac 続き10)
Status: in_progress(新保さんへの共有完了、岩田さんTeams送信/JTI EUR確認/PowerApps確認対応が残)
What: 本人依頼で yasufumi.shinpo@dentsu.co.jp(閲覧確認)に権限付与。①PBI Viewer(REST) ②SharePointメンバーグループ(id5) ③Power Apps CanView(通知なし) 完了・一覧で確認済み。④RLS「全件」は本人が手動追加済み(本人申告)。Power Appsのトークンは make.powerapps.com 詳細ページ通信から api.bap.microsoft.com(bearerはapi.powerapps.comにも有効)と graph.microsoft.com を捕捉、Graphでoid取得→modifyPermissions。旧方式(api.powerapps.comホスト捕捉)は通信先変更で取れない。保存: scripts/share_user.js <email>(SP+PowerApps。PBI ViewerとRLSは別)。※share_user.jsのPA部は書き換え後未実行(構文のみ確認)。
Next: 岩田さんへTeams送信(新保さんも同文で可)、JTI Global CXM EUR870万の元xlsm単位確認、Power Apps公開版の確認結果対応。

## 2026-11-19(会社Mac)
Status: in_progress(来週の導入前検証ミーティング用シナリオ作成済み)
What: 検証シナリオ67件+当日ストーリー8本+テストデータ12件+Go/NoGo12観点を `DentsuCRM_GBC/メモ/DentsuCRM_GBC_検証シナリオ_20261119.xlsx` に作成。JCI投入28件を分析(全件Out-Out/JP=TRUE、売上ゼロ8件、案件名30字超11件、売上最大38.9億)しテストデータに反映。ブラウザ/実環境のテストは未実施。
Next: 本人がシナリオの優先度・当日ストーリーを確認。事前にClaude側で可能なC優先(性能・フロー動作・書き出し)を実施するか判断。

## 2026-11-19(会社Mac 続き)
Status: in_progress(実機検証の一部完了、本人のログインでaicon 9228起動)
What: 9228をaicon-botで起動し本人ログイン→REST検証。採番OK(同時4件)、為替13通貨×2026-01のみ(MYR等欠落・過去月は円換算0)、重複見込を防げない、進捗報告の連続投入でフロー②が上書き競合(フェーズ未反映)。テストデータは削除済み(28/21/0に復帰)。結果は メモ/DentsuCRM_GBC_検証シナリオ_20261119_03.xlsx シート6。
Next: 本人が結果確認。未実施=リマインドフロー(停止中)・1,000件規模の性能・JCI書き出し(G系)。修正(為替マスタ追加/フロー②の競合/重複防止/保存失敗通知)の着手判断。

## 2026-11-19(会社Mac 続き2)
Status: in_progress(検証で見つかった4点を修正・公開済み)
What: 為替マスタ追加(MYR等+過去月暫定)、フロー②同時実行1、アプリに重複/入力チェックとIfError通知を追加→公開(変更済み11/19 16:23)。注意: MCP compileはStudio初回の「ようこそ」ダイアログ(iframe内『スキップ』exact)が残っているとハング(30分)。公開は『上書き保存』→『公開』→ダイアログ内ボタン(getByRole last)で、詳細ページの『変更済み』時刻で確認(versions APIは当てにならない)。結果: メモ/…検証シナリオ_20261119_04.xlsx
Next: 公開版アプリでの重複拒否・失敗通知の画面確認、未実施(リマインド/性能/JCI書き出し)。

## 2026-11-19(会社Mac 続き3)
Status: in_progress(自動為替・報告履歴・未実施3項目を実施。残=公開版アプリの画面確認)
What: ①為替自動更新(update_fx.js+launchd、memory dentsucrm_fx_auto_update) ②報告フォーム/履歴を拡張しアプリ公開(17:20) ③リマインドフロー動作OK(Stopped維持) ④規模試験(案件1,000/見込3,000/報告5,200)→SP側は高速、Power Appsは2,000行制限のためDealRef数値列(索引)を追加して委任可能に ⑤JCI書き出し(export_jci.js→build_jci_xlsx.py→build_import_csv.py)通過。テストデータは全削除(28/21/0)、フロー3本はStarted。結果: メモ/DentsuCRM_GBC_検証シナリオ_20261119_05.xlsx
Next: 公開版アプリで報告登録・重複拒否・失敗通知の画面確認。案件一覧が2,000案件超になる前に再設計。500件超でリマインド取得にフィルタ。

## 2026-11-20(会社Mac)
Status: in_progress(山本高之さん権限付与の準備中。9228がaiconのログイン待ち)
What: 検証テストに山本高之さん(yamamoto.takayuki@dentsu.co.jp、Outlook履歴で氏名とアドレス一致を確認)を追加する依頼。9228(aicon-bot)が停止中だったため起動、ログイン画面で本人ログイン待ち。share_user.js(SP+PowerApps)とPBI Viewer(REST)を実行予定。
Next: ログイン後 share_user.js yamamoto.takayuki@dentsu.co.jp → PBI Viewer → RLS「全件」は手動 → 公開版アプリの画面確認(報告登録・重複拒否・失敗通知)。
(続き) 山本高之さん: SP(id5)・Power Apps CanView・PBI Viewer 付与完了(一覧で確認)。RLS「全件」は本人が手動付与(セキュリティ画面を表示済み)。Next: 公開版アプリの画面確認。

## 2026-11-20(会社Mac 続き)
Status: in_progress(山本さん権限付与完了。公開版アプリの画面確認は一部実施、残=月別見込の重複拒否・保存失敗通知)
What: 山本高之さんにSP/PowerApps/PBI Viewerを付与、RLS「全件」は本人が付与済み。公開版アプリ(aicon 9228)は初回データ接続の同意を本人が押して表示OK。確認結果: 一覧28件・全案件切替OK、新規案件/報告画面の表示OK、報告内容が空→「報告内容を入力してください」で拒否OK。案件名「Toyota BX」重複は案件側にチェック無く保存された(重複チェックは月別見込側の想定で未確認)→テスト行(ID1044)は削除済み(28件に復帰)。スクショ: メモ/screens/app_*.png。スクリプト: scripts/app_probe*.js, list_deals_title.js(案件名で検索/ID指定削除), close_app_tabs.js。
Next: 月別見込の重複拒否と保存失敗通知の確認(テスト案件を作って削除する形)。案件名の重複を拒否するか判断(山本さんテストで同名案件が出うる)。

## 2026-11-20(会社Mac 続き2)
Status: in_progress(案件名の重複拒否を実装・公開済み。公開版での拒否確認が残り)
What: 本人指示で案件名の重複を拒否。DealScreen.pa.yaml(powerapps_yaml、gen_deal_screen.pyは現行より古いので直編集)の保存OnSelectに `CountRows(Filter(案件, Title = Trim(f_Title.Text))) > If(varNew, 0, 1)` なら Notify(同じ案件名がすでに登録されています…) を追加。MCP connect→sync→compile(エラー0、委任警告のみ)→Studio再読込後に保存(青)→公開アイコン(1452,70)→『このバージョンの公開』(782,581)を座標クリック。公開は詳細ページの『変更済み』13:54:55で確認。注意: Studioを開いたまま compile しても保存ボタンがグレーで公開が反映されない→Studioをreloadすると保存が有効になる。公開後は新版でaiconのデータ接続同意ダイアログが再表示(押すのは本人。山本さん等も初回は同意が出る想定)。テスト中に誤って重複行(ID1044/1045/1046/1047)を作り全て削除済み(Toyota BXはD-000008のみ、28件)。
Next: 本人が9228のアプリタブで『許可』→公開版で重複拒否を再確認(「Toyota BX」で保存→エラー表示、行が増えないこと)。月別見込の重複拒否・保存失敗通知の確認。
(続き) 13:5x 本人が同意を押下→公開版で「Toyota BX」保存が拒否されエラー表示、行は増えず(Toyota BXはD-000008のみ)。案件名の重複拒否は完了。Studioタブ(9228)は常駐のまま。
Next: 月別見込の重複拒否・保存失敗通知の確認(テスト案件を作って削除)。山本さんへの案内(Power Appsのリンク・初回に同意が出る旨)。

## 2026-11-20(会社Mac 続き3)
Status: in_progress(月別見込の重複拒否を公開版で確認OK。残=保存失敗通知の実機確認、山本さん案内)
What: 公開版(aicon 9228)でテスト案件を作り、月別見込を同月・同確度(A/JPY/100)で2回追加→2回目は「同じ発生月・確度の見込が既にあります…」で拒否、行は1件のまま。売上が追加後に空欄に戻る仕様で、再入力しないと「売上か売総利益…」が先に出る。テスト案件6件(ID1048-1053)と見込行2件は削除済み(案件28件に復帰)。スクリプト: scripts/app_fc_test.js(作成+月別見込2回追加), del_fc_test.js(ZZ_月別見込テスト*の案件・見込を一括削除)。
Next: 保存失敗通知(IfErrorのNotify、DealScreen.pa.yaml 39/103行・1165/1189行)は失敗を起こす手段(権限のないユーザー/通信断)が要り、実機未確認。山本さんの初回アクセス時に権限エラー等が出たら確認。山本さんへの案内(Power Appsリンク・初回に同意が出る旨)。

## 2026-11-20(会社Mac 続き4)
Status: in_progress(追加デバッグ計画を作成。テストは本人が別モデルで実施)
What: メモ/DentsuCRM_GBC_追加デバッグ計画_20261120.md を作成。A=X-01編集時の改名で重複判定がすり抜ける疑い(式 `> If(varNew,0,1)`)/X-02表記ゆれ/X-03無変更保存で他列が消えないか/X-04保存失敗通知(CDPオフライン)/X-05タイムゾーン(CDP setTimezoneOverride)/X-06採番前に見込追加、B=X-07同時追加/X-08数値境界/X-09過去日報告で最終報告日巻き戻り/X-10見込削除に確認なし・エラー文「修正」と機能不一致/X-11フロー失敗検知、C=実ユーザー3件。実施者向けの環境・スクリプト・公開手順も記載。
Next: 別モデルが計画に沿って実施→結果を検証シナリオ_20261120.xlsx「7_追加デバッグ」へ。

## 2026-11-20(会社Mac 続き5)
Status: in_progress(追加デバッグA実施済み。修正の公開が自動判定でブロック→本人判断待ち)
What: 計画書の優先度A X-01〜X-06を実施。X-01=不具合(別案件と同名に改名できる)、X-06=軽微(採番前の見込タイトルの案件ID空)、X-02/03/04/05=合格。詳細=メモ/DentsuCRM_GBC_追加デバッグ結果_優先度A_20261120.md。DealScreen.pa.yamlを修正(重複判定を自分以外に、採番前ID補完)、MCP sync→compile(エラー0)済み。pub6.js(座標クリック公開)はauto modeに拒否され未公開。スクリプト置き場 /tmp/xdbg(x01〜x06.js、sp.js)。
Next: 本人が公開を許可→reload_studio.js→pub6.js→X-01(ID1054/1055残置)とX-06再テスト→【テスト】X01_B削除(28件に戻す)。その後優先度B。
(続き6) 15:33 本人許可で修正を公開。X-01/X-06とも公開版で再テスト合格、テスト行削除(案件28/見込21/報告0)。公開は pub6.js の座標クリックだと通知トーストに阻まれたため、DOMで「公開」ボタン→「このバージョンの公開」を押す方式(/tmp/xdbg/pubdom.js相当)で成功。要望: クライアントブリーフ・提案資料のアップロード。Status: in_progress
Next: アップロード機能の方式決定→実装。優先度B(X-07〜X-11)。xlsx「7_追加デバッグ」への追記。

## 2026-11-20(会社Mac 続き7)
Status: in_progress(資料アップロード=添付方式を実装・compile済み。公開は本人許可待ち)
What: 方式=案件リストのSP添付(案件リストは EnableAttachments=true 確認済み)。DealScreen.pa.yamlに5つ目のタブ「資料」(dTab5、新規案件は無効)・a_form(Form/ClassicAttachmentsEdit カード、Item=varDeal)・「添付を保存」(SubmitForm)を追加。MCP connect→sync→compile エラー0(委任警告のみ既存)。元ファイル退避=/tmp/xdbg/DealScreen.pa.yaml.before_att。playwrightは NODE_PATH=/Users/d14461/sharepoint-capture/node_modules で動く。
Next: 本人許可→reload_studio.js→保存→DOM公開(pubdom.js)→公開版で添付追加/削除/保存をテスト(テスト案件を作って削除、案件28件に戻す)。ライブラリ案はやめ。優先度B(X-07〜X-11)。

## 2026-11-20(会社Mac 続き8)
Status: in_progress(資料タブを公開済み15:53。公開版の同意ダイアログ待ち)
What: 本人許可で reload_studio→save.js→pubdom.js で公開成功(Studioツリーに5タブ確認)。公開版を開くと新版の同意ダイアログが出て、att_test.js(/tmp/xdbg、テスト案件ZZ_添付テスト作成→資料タブ→添付→保存)が停止。9228に公開版のタブを開いた状態で、本人が『許可』を押す待ち。残置テスト案件: D-001067 ZZ_添付テスト(完了後に削除、28件に戻す)。
Next: 許可後 att_test.js 再実行→SP APIで添付確認→テスト案件削除→優先度B(X-07〜X-11)。

## 2026-11-20(会社Mac 続き9)
Status: in_progress(資料タブの添付を修正・公開16:03・公開版で動作確認OK。次=優先度B)
What: 初版は添付カードに子コントロールが無く空→ModernAttachments(ドラッグ&ドロップ+クリック選択)をカード内に明示配置、Default=ThisItem.'{Attachments}'(案件DSの添付列は {Attachments} LazyTable)、Item=LookUp(案件,ID=varDeal.ID)。公開版で新規案件→資料→ファイル選択→「添付を保存」→SP APIで AttachmentFiles に保存確認。テスト案件(1067-1069)は削除、案件28件に復帰。公開後は反映に1〜2分かかり、新版初回は同意ダイアログ(本人)。スクリプト/tmp/xdbg/att_test.js・save.js・pubdom.js。
Next: 優先度B X-07〜X-11 → xlsx「7_追加デバッグ」。

## 2026-11-20(会社Mac 続き10)
Status: in_progress(優先度B実施。X-09/X-10は修正待ち判断)
What: 結果=メモ/DentsuCRM_GBC_追加デバッグ結果_優先度B_20261120.md。X-09不具合(過去日報告で最終報告日が巻き戻る)、X-10不具合(軽、削除確認なし・文言不一致)、X-08軽微(負数・小数が通る)、X-11合格(未登録月は直近レート補完、失敗通知は作成者のみ)、X-07は未実施(設計上両方通る)。データは28/21/0に復帰。
Next: 本人判断→X-09(フロー最終報告日更新を「新しい日付のみ更新」に)とX-10(削除確認+文言)を修正・公開。xlsx「7_追加デバッグ」へ追記。優先度C(山本さん試用)。

## 2026-11-25(会社Mac 続き11)
Status: in_progress(一覧のExcel(CSV)出力を実装・公開・検証済み。X-09/X-10修正とxlsx「7_追加デバッグ」追記は未着手)
What: 案件一覧画面(Screen1.pa.yaml)に「Excel出力」ボタン(lstExport)。表示中(絞り込み後)の案件を案件の全登録61列でCSV(UTF-8 BOM)出力。Power AppsのDownloadはデータURIを拒否(「URLが無効」)→フロー「DentsuCRM_一覧CSV出力」(id e75b412b-65ec-4fe5-9c45-c6dedb285915、PowerApp trigger)がCSVをSP「ドキュメント」直下に「案件一覧_日時_xxxx.csv」で保存しダウンロードURL(download.aspx?SourceUrl=)を返す→アプリがDownload(url)。ID列はText(ID)にしないと配列が数値型になり'D-000006'変換エラー。公開版(全案件28件)で61列×28行を確認。件数表示lstCountはヘッダー右へ移動。Studioは9228(profile powerautomate-aicon-bot)を起動してaiconログイン後、sync→scratchpad/sync2→compile→reload_studio/publish_studio save,publish/pub_confirm。フロー追加はStudioの「すべて表示→Power Automate→フローの追加」。公開のたびに同意ダイアログ(本人)。
Next: ドキュメント直下に出力CSVが溜まる(定期削除フローは必要なら)。月別見込・進捗報告の出力は希望があれば。X-09/X-10修正→xlsx「7_追加デバッグ」追記→優先度C。

## 2026-11-25(会社Mac 続き12)
Status: in_progress(X-09/X-10修正・公開、xlsx「7_追加デバッグ」作成済み。月別見込・進捗報告の同一Excel出力は方式待ち)
What: X-09=フロー「最終報告日更新」(ddabfc84-…)を「報告日が現在の最終報告日以降のときだけ更新」に変更、SP REST経由で再テスト合格(テスト案件1072/1073・報告削除、28/21/0に復帰)。X-10=DealScreenの見込削除を2段階(「削除する?」)、重複文言修正、MCP compile(エラー0)→保存→公開(pubc.js相当: 「公開」→「このバージョンの公開」)。公開版の動作確認は新版の同意ダイアログ後。xlsx=メモ/DentsuCRM_GBC_検証シナリオ_20261125.xlsx(7_追加デバッグ=X-01〜X-13+C)。Excel出力の複数シート化: CSVは1シート不可。SpreadsheetML 2003(.xls)をMac Excelで開く試験は窓が出ず不可。実xlsxはExcel Online(Business)コネクタ(新規接続の同意が必要)+テンプレ/Office Script案。
Next: 本人に方式確認(Excelコネクタ接続の同意可否/または3CSV)→実装。X-10の公開版確認。優先度C。

## 2026-11-25(会社Mac 続き13)
Status: in_progress(3シートxlsx出力を実装・公開。公開版の同意ダイアログ(本人「許可」)待ち)
What: 方針=実xlsx。Excel Online(Business)接続はaiconに既存(shared-excelonlinebu-cc0c2b70-…)。フロー「DentsuCRM_一覧CSV出力」(e75b412b)を改修: 空xlsxをSP作成→Office Script(SP Shared Documents/_scripts/export.osts、RunScriptProdV2)で案件/月別見込/進捗報告の3シートを書込→download URL。アプリのcsv引数に3CSVを「@@@SHEET@@@」区切りで連結して渡す(Screen1 lstExport)。X-08=仕様どおり、X-C=対応済みで xlsx 7_追加デバッグ更新(_20261125_01)。フロー改修前定義=/tmp/xl/csvflow_before.json。Excel接続はInvoker扱い(使う人のExcel接続が必要)。
Next: 同意→dl4.js(/tmp)で出力検証(3シート・行数)→Office Script不具合なら修正。.osts形式(parametersInfo等)は未検証。

## 2026-11-25(会社Mac 続き14)
Status: in_progress(3シートxlsx出力: 公開版でExcel接続エラー。アプリへExcel接続追加の座標クリックが許可待ち)
What: 公開版でExcel出力→「InvokerConnectionOverrideFailed: shared_excelonlinebusiness の接続が無い」。原因=フローがExcel(Invoker)を使うがアプリ側にExcel接続が無い。対処=Studio「データ→データの追加→コネクタ→Excel Online (Business)→aicon接続」を選んでアプリに接続を追加→再公開(→利用者ごとに初回同意)。Studioの接続行クリックが座標クリックで、auto modeに拒否された(本人許可待ち)。9228のStudioは「Excel Online (Business)」の接続選択画面を開いたまま。
Next: 本人が許可(またはStudioで接続行を手で選択)→接続追加→保存→公開→dl4.js(/tmp、同意後に再実行)で3シート確認。フロー側(e75b412b)は改修済み、改修前定義 /tmp/xl/csvflow_before.json。出力xlsxの中身(Office Script)は未検証。

## 2026-11-25(会社Mac 続き15)
Status: in_progress(アプリにExcel接続を追加→保存→再公開(16:44:28)済み。公開版の同意ダイアログ(本人「許可」)待ち)
What: 座標クリック1回は効かず(接続行は押しても画面が進まない)、DOM経由で進めた。Studioの内容は iframe(authoring.jp-il101…/embed)内。手順=データ→データの追加→コネクタ→Excel Online (Business)→接続行(aicon)をDOMクリック→場所=SharePoint Site - DentsuCRM_GBC→ドキュメント→_scripts→connector_anchor.xlsx→Table1→識別子=自動生成→接続。Excel接続はテーブル付きファイルが必須だったため、足場用 connector_anchor.xlsx(Table1付き)を SP「ドキュメント/_scripts」へアップロード(削除しないこと。接続が参照)。右上の「Publish successful」トーストが選択欄に被るので、DOMで force click。公開は /tmp/pubc.js。公開版を開くと同意ダイアログ(consentService iframe)が出て、/tmp/dl4.js はクリックが遮られ停止(9228に公開版タブが開いたまま)。
Next: 本人が公開版タブで「許可」→ NODE_PATH=/Users/d14461/sharepoint-capture/node_modules node /tmp/dl4.js /tmp/xl/out.xlsx(古いバージョン表示なら待って再試行)→出力xlsxの3シート・行数確認→Office Script不具合なら修正。他の利用者も初回に同意が出る。

## 2026-11-25(会社Mac 続き16)
Status: in_progress(公開版で同じInvokerConnectionOverrideFailedが再現。Studioでフローの再追加が必要と見て、座標クリックがauto modeに拒否され停止)
What: 同意後も公開版(全案件28件でExcel出力)で「shared_excelonlinebusiness の接続がAPIMヘッダに無い」。アプリには Excel Online (Business)/Table1 を追加し再公開(16:44:28)済みだが、フロー側の接続要件がアプリに反映されていない疑い。別件の不具合: アプリのExcel出力は失敗時も「ダウンロードしました」を出す(Screen1 lstExport OnSelect。フロー戻り値のエラー判定が無い)。CDP接続が未応答タブで詰まったため、私が開いた不要タブ4つを閉じて回復(/json/close)。スクリプト/tmp/xl/run3.js(既存公開版タブで全案件→Excel出力→メッセージ監視)。Studio: 左「…」→Power Automate でフロー「DentsuCRM_一覧CSV出力」が「アプリ内」にある。
Next: (本人許可後) Studioのフロー行「…」→削除→「フローの追加」で同フローを再追加→Screen1のlstExport式を再確認→保存→公開→run3.jsで再検証。それでもだめならフローのExcelアクションをInvoker→埋め込み接続(aicon)に変える案。あわせて lstExport のエラー判定(成功時のみ「ダウンロードしました」)を修正。

## 2026-11-25(会社Mac 続き17)
Status: done(一覧のExcel出力=3シートxlsxが公開版で動作。案件28行×61列/月別見込21行/進捗報告0行を検証、見出し固定あり)
What: InvokerConnectionOverrideFailedは、Studioのフロー行「…」→「最新の情報に更新」で解消(削除→再追加は不要だった)。次のエラー「スクリプト識別子の形式が無効」→scriptIdはSPのdriveItem ID(01JSES…)を素のまま渡す(ピッカーのlistTreeが返す value と同一。ms-officescript://形式は不可)。取得は https://…/sites/DentsuCRM_GBC/_api/v2.0/drive/root:/_scripts/export.osts?select=id。.ostsのキーは `parameterInfo`(単数)+その中に returnSchema も必要(`parametersInfo`だと引数が認識されない)。スクリプト内は ws.getFreezePanes().freezeRows(1)。lstExport は IfError で失敗時に「Excel出力に失敗しました: …」を表示(成功時のみ「ダウンロードしました」)。フロー更新はFlow API PATCH(/tmp/xl/try.sh, patch.json)。保存・公開済み。
Next: SPドキュメント直下に案件一覧_*.csv/xlsxが溜まる(テスト出力含む)→必要なら整理・定期削除。Excel出力は利用者ごとにExcel接続の同意が必要。優先度C(山本さん試用)。

## 2026-11-25(会社Mac 続き18)
Status: done(Excel出力のダウンロードが始まらない件を修正・公開・実ダウンロード確認)
What: 原因=フロー完了まで約7秒かかり、Download()がボタン押下の直後扱いでなくなりブラウザにブロックされる(URL自体は正常)。対処=lstExport を2段階化: 1回目「Excel出力」でxlsx作成(varCsvUrl/varCsvKey保持)→ボタン表示が「ダウンロード」に変わる→2回目でDownload()。表示中の案件IDが変わると(varCsvKey不一致)「Excel出力」に戻り古いファイルは落とせない。公開版で2回クリック→xlsx受信(案件28×61/月別見込/進捗報告)確認済み。検証スクリプト /tmp/xl/dl5.js。
Next: SPドキュメント直下のテスト出力の整理(必要なら)。優先度C(山本さん試用)。

## 2026-11-27(会社Mac 続き19)
Status: in_progress(案件ごとの直リンク。aiconの再ログイン待ち)
What: 依頼=修正指示を受けた人がすぐ開けるよう案件ごとのURLを持たせる。方式=公開版URL+`&DealID=D-000012`をアプリが受けて該当案件を直接開く(Screen1 OnVisibleで1回だけParam処理)、案件画面に「リンクをコピー」、Excel出力に「案件URL」列、SPリストに「アプリで開く」、リマインドメールのリンクもアプリ直リンクへ。9228(powerautomate-aicon-bot)を起動→サインイン画面。ローカルのScreen1.pa.yamlは2段階DL前の旧版なので必ずsyncしてから編集。
Next: 本人がログイン→`node scripts/open_studio.js`→MCP connect→sync→実装→compile→公開(確認不要)→公開版で直リンク確認。

## 2026-11-27(会社Mac 続き20)
Status: in_progress(直リンクを実装・保存・公開済み。公開版の同意ダイアログ(本人「許可」)待ち)
What: App.OnStartでParam("DealID")を受けvarDeal設定→Screen1のlstLinkTimerでDealScreenへ。DealScreenに「リンクをコピー」(dCopyLink)。Excel出力の案件シート末尾に「案件URL」列。リポジトリのpowerapps_yaml/は公開版に更新(2段階DL込み)。9228に D-000006 の直リンクを開いたタブあり。
Next: 許可後→直リンクで案件画面が開くか・コピー・無効ID警告・Excelの案件URL列を確認→SPリストの「アプリで開く」列とリマインドメール(make_flows_api.py F4、Stoppedのまま)のリンク差し替え。

## 2026-11-27(会社Mac 続き21)
Status: done(案件ごとの直リンクを公開・検証済み)
What: 公開版でD-000006が直接開く/リンクをコピー(クリップボード確認)/無効IDの警告/Excel「案件URL」列を確認。長い案件名の重なりを修正し再公開。SP案件一覧3ビューに「アプリ」列、リマインドフロー(Stopped維持)のリンク差し替え。本人から「最大登録件数の制限は?」→回答(README末尾)。
Next: 希望があれば100件超のExcel出力欠けを試験・修正。優先度C(山本さん試用)。
(続き21の訂正) 見出しの重なり修正は公開済みだが、新版の同意ダイアログが再度出たため画面確認は未実施。

## 2026-11-27(会社Mac 続き22)
Status: done(過去JCI448件を取込み、公開版で表示確認。案件476/月別見込283)
What: 出典=SF全件出力11/25。DealRef未設定で月別見込が出ない不具合を補完・スクリプト修正。同名案件(33件)の保存拒否を修正して公開(公開後の画面確認は同意ダイアログのため未実施)。詳細は作業フォルダREADME。
Next: 本人判断=既存28件をSF最新へ更新(7件フェーズ差)/月別見込画面に売総の円換算列を出す/未解決クライアント3社のマスタ追加。PBIは次回更新で件数が増える。

## 2026-11-27(会社Mac 続き23)
Status: in_progress(データ更新は完了・検証済み。アプリの売総円換算列は未着手)
What: SF出力11/26 16:55で既存分を更新(案件28件、月別見込 更新14/追加1/ごみ箱6)。再突合の差分0(IDR2件はSFに円額がなくCRMのレートを維持)。scripts/diff_sf_update.py→apply_sf_update.js、更新前=data/backup_before_sf_update_20261127.json。MCP canvas-authoring の connect が長時間返らず本人が中断(原因未確認、認証待ちの可能性)。DealScreenは未変更。別件: 11/27 9:30のSF定期DL(QBR)が9226接続エラー(Browser context management is not supported)で失敗、再実行は本人確認待ち。
Next: DealScreen月別見込に「円換算(売総)」列(m_gpの円換算、JPYはそのまま。m_h6/m_rmをX+160。円換算(売上)もJPY対応)→compile→保存→公開。connectは本人の了解後に再試行。

## 2026-11-27(会社Mac 続き24) — 一旦停止、11/30(月)に再開
Status: in_progress(打合せフィードバックを受領。設計・実装は未着手)
依頼(本人): D-001522(タイ味の素 新商品ローンチ(テスト))に書き込んだフィードバックを読む(欄の用途と違う書き込みも含むので判断して読む)。要点=①月別見込タブ・報告タブは不要。登録画面を「登録者情報/クライアントブリーフ/競合情報・結果」の3エリアが見た目で分かる形に。②都度報告ではなく、現地担当が数字・競合・結果を変更→変更内容が東京へ報告され、変更箇所は数日間色が付き入力者にも分かる。③最初にブリーフをアップロード→分かる項目を自動入力(Dify API可)。④不明点は質問する。
D-001522の書き込み(原文の要約):
- 拠点・国: 選択式。左ブロック=登録者情報、右2ブロック=ブリーフ概要。ログイン者情報をプリセット
- クライアントを選べない場合はクライアント備考へ
- 必須は*表示、残り0なども分かる
- ブリーフを先にアップロード→自動入力。拠点の入力は極力なし、足りない所だけAIがヒアリング(案件概要もそこで)
- 結果の時に提案書を入れてもらってDONE
- タブは3つ: 案件入力→担当Agency・競合など→結果(結果判明日からプッシュでリマインド)
- 敗因勝因の自由記入欄がない
- 月別見込は拠点が入れなくて良い
- 責任者=新保さんをプリセット
- 事務局からの連絡/拠点からの連絡の欄(日付は自動)。一覧に事務局コメント(例:ピッチが終わっているはずなので結果入力を)と要注意マークを表示
- 完了日はピッチ完了日なので入力不要。JCIチェックボックス非表示
- dentsu.comのアドレスでアカウントを取り(本人)、comの中で構築した方が良い
- APACのTier1/Tier2分析(裏でマスタ管理)
- 外貨→「予算外貨」に改名。売上はいったん残す
打合せ録画: OneDrive「レコーディング/DentsuCRM_GBC テスト-20261127_160420-会議の録音.mp4」(driveItem 01SMLLV7UTYCE3END4IFHLT4P4A3WGQLQ6)。SharePointのmedia/transcripts APIは0件(本人の9226で確認)。次の候補=会議の振り返り画面の文字起こしタブ、無ければ録画をDLして文字起こし。
環境: 19時頃9228/9226は停止していた→9229(aicon)と9226を画面外で起動し直した。レコード読取は9229で成功。open_studio.js等の既存スクリプトは9228指定のままなので9229へ直して使う。
未完: 月別見込の売総円換算列(今回のFBで月別見込タブ自体が不要になるため、作らない方向を本人に確認)。SF定期DL(11/27 9:30失敗)の原因調査は未着手。
Next(月曜): 文字起こし取得→FBと統合した改修案+質問を本人に提示(実装は回答後)。

## 2026-11-30(会社Mac 続き25)
Status: in_progress(改修案と質問Q1〜Q12を本人に提示。回答待ち・未実装)
What: 11/27打合せ録画は音声が全区間デジタル無音(afconvert+振幅確認)で文字起こし不可、映像はアプリ操作のみ。D-001522(ID1522)全欄を9229で再読込。案はDentsuCRM_GBC/メモ/改修案と質問_20261130.md。
Next: 本人の回答→実装(MCP connect/open_studio.js等は9228指定→9229に直す)。

## 2026-11-30(会社Mac 続き26) — 回答受領、実装開始
Status: in_progress
回答(本人): タブ4つ(①登録者情報②クライアントブリーフ③ピッチ体制=自社・競合・GBC ④結果)/必須*と「必須残りN件」は全タブ右上に常時/予算は「クライアントバジェット(外貨)」/AI自動入力は無料の方法で(Dify APIは使える。ブリーフをdentsu JapanのDifyに入れてよい)/月別見込は結果判明日の月にその金額を確度Bで自動登録/円換算列は入れる(自動計算表示のみ)/必須項目は元のJCI Excelで確認/東京通知=全欄対象、事務局へTeams1日2回/色付け7日、設定画面で変更可/リマインド=メール+Teams/提案書は失注でも必須(辞退・中止は不要)/結果判明日から一定期間(約3ヶ月、JCI記入依頼のルール)で追わない/Tier分類は後で本人が送る/dentsu.comは未取得→今の環境を更新して動きを見る。打合せ録画は本人がミュートにしていた。
調査(11/30): JCI Format ver20261125の必須=24(フェーズ/案件名/担当駐在員名/クライアント/地域/市場/ピッチ種別/実施日/結果判明日/外貨/外貨Group売総/スコープ/ブランド名/提供サービス/契約期間/リードAgency/競合グループその他(条件)/競合Agency名/獲得グループその他(条件)/獲得Agency名/GBCサポート/BPサポート/勝因敗因 …「確認中」は未入力扱い、勝因敗因=その他なら自由記入必須)。追いかけ終了=結果判明日から60日(update_pitch_list.py CLOSE_DAYS_THRESHOLD)。
中断(11/30): 9229でStudioは開けた(サインインはボタン押下のみで通過)。canvas-authoring MCPのconnectにlogin_hint=aiconを渡した後、sync_canvasが30分無応答でタイムアウト。原因=MCPが本人の既定ブラウザにMicrosoftのサインイン画面(localhost:1234へ戻る)を開き、入力待ちになっていた(本人が指摘)。アプリは未変更。次回MCPを使う前に本人へ「サインイン画面が出る」と伝えて了解を得る。
Next: 本人の返事待ち(認証方法)。実装順=①SPの列・リスト追加 ②アプリ4タブ化ほか(MCPかStudio) ③変更履歴・色付け・設定画面・連絡欄・一覧の要注意 ④ブリーフAI読取(会社Mac常駐スクリプト→Dify) ⑤通知(Teams1日2回)・リマインド(メール+Teams、結果判明日から60日で終了、まず本人宛テスト)。決定済み仕様は続き26と調査メモ。タブ名は ①登録者情報②クライアントブリーフ③ピッチ体制④結果 で提案済み。

## 2026-11-30(会社Mac 続き27)
Status: in_progress(SPの列・リスト追加は完了。アプリ改修はcanvas MCPの認証方法で本人判断待ち)
What: scripts/add_v3_schema.js(冪等、9229=aicon)で追加・再確認差分0。案件: BriefStatus(読取待ち/読取中/完了/失敗)/BriefResult/BriefFileNames/ProposalFileNames/HqNote/HqNoteAt。月別見込: AutoFromDeal。新リスト: ChangeLog(変更履歴: DealRef,FieldKey,FieldLabel,OldValue,NewValue,ChangedByName,ChangedAt,Notified)/DealMessages(連絡: DealRef,Side,Body,AuthorName,PostedAt)/AppSettings(設定: HighlightDays=7,ReminderStopDays=60,HqUsers,DefaultOwnerName=新保 泰史)。拠点マスタは0件→拠点・国の選択肢は市場(国)一覧を使う案。勝因敗因の自由記入はFreeNoteを流用予定。
認証: devicecode方式はコードは出る(普段のブラウザは開かない)が、aiconでの承認が「アクセス権がありません」(条件付きアクセスで拒否)。再試行しない。list_accountsには masaki.nakamura@dentsu.co.jp がキャッシュ済み。MCPをstdioで自前起動する方法=elicitation対応クライアント+PATH先頭にダミーopen。
Next: 本人が方式を選択 → アプリ4タブ化。
(続き27追記) 本人に認証コードの目的を説明。接続方式の選択待ち: A=MCPキャッシュ済みの中村アカウント(推奨、編集権限は未確認。権限付与が要る場合は事前確認)/B=通常サインイン画面を9229に出す(失敗時は普段のブラウザが1回開く可能性)/C=MCPなしで9229のStudioにコード貼り付け。

## 2026-11-30(会社Mac 続き28) — 4タブ版を実装・保存(未公開)
Status: in_progress
What:
- 方式A成功: canvas MCPを自前のstdioドライバで起動(PATH先頭にダミーopen)、login_hint=masaki.nakamura@dentsu.co.jp で無操作接続。ブラウザは開かず(blocked 0件)。組み込みMCPのconnectは使わない。
- Studio(9229)でDOM操作により 変更履歴・連絡・設定 をデータ追加、案件・月別見込を最新化。
- DentsuCRM_GBC/powerapps_gen/gen_v3.py で生成→compile エラー0(委任警告8)→Studio保存ボタン押下。内容=4タブ/必須*と「必須残りN件」(JCI様式の条件)/担当駐在員名・ブランド名・GBCサポート・BPサポート追加/添付は②ブリーフ・④提案書/完了日・JPチェック非表示(新規はJP=true)/変更履歴+黄色/連絡欄/結果判明月に確度Bで月別見込を自動登録(手入力行ある案件は触らない)/円換算(参考)/一覧の要注意・事務局コメント・「結果を入力」/事務局の設定パネル。月別見込・報告タブは廃止(データは残す)。
- 「予算は クライアントバジェット(外貨)」は通貨欄の名称と解釈(要本人確認)。
- 道具: powerapps_gen/v3_tools(drv.py,mc.sh,各DOMスクリプト。作業フォルダにコピーして使う。ダミーopenは noopen/open に置く)。gen_v3の入力は powerapps_gen/v3_base(改修前sync)、現状は v3_unpublished。公開版の控えは powerapps_yaml のまま。
- 9229はStudioの再読込で一度CDP無応答→当該タブを /json/close して開き直しで回復。画像Readはhookで停止中(解除フラグ作成はauto modeが拒否。回避しない。Difyか geo.js で確認)。
Next: (1)Studioプレビュー(先にApp右クリック→OnStart実行)で拠点・国の欄が正しい位置に出るか geo.js/pos.js で再確認 (2)保存・新規・添付・連絡・月別自動登録の動作テスト(テスト案件は削除、案件476を維持) (3)公開→aiconの同意ダイアログは本人 (4)④ブリーフAI読取 ⑤通知(Teams1日2回)・リマインド。公開版・利用者への影響はまだ無い。
(続き28追記) 拠点・国の欄の修正は再compile後に読み戻しで反映確認(v3_unpublished=その状態)、Studioの保存ボタンも押下。保存版に残ったかは次回、接続→syncで「現在の値」の有無を確認(無ければv3_unpublishedをcompile→保存)。MCPセッションはStudioタブを閉じると401になる→ドライバ再起動で再接続可。

## 2026-11-30(会社Mac 続き29) — 4タブ版を公開
Status: in_progress(公開済み12:10。公開版は同意ダイアログ待ち。AI取り込みは方式の判断待ち)
What:
- 方式Aで接続→再読込で保存版を確認→プレビューで画面・動作テスト→不具合を修正して公開。修正=新規の拠点・国に前回の自由記述が引き継がれる/複数選択7欄が未入力でも入力済み扱い(未選択のSelectedItemsはBlank→Coalesce(CountRows,0)=0)/日付欄が2027/01/15の手入力を受け付けない(Format指定)/一覧の行に開く処理を直接指定+「開く」ボタン/重複名チェックと月別見込の絞り込みを一旦取り込み方式に。
- テストデータは削除。件数=案件477・月別278。
- AI Builder調査: aicon=FLOW/POWERAPPS_O365_P3のみ(premium=false)。環境にはAI Builder容量あり表示、購入クレジット・試用なし。MS Learn: AI Builderアクション入りフローはPremium必須、2026-11-01以降の新規/更新ライセンスはクレジット付与なし。本人アカウント(9226)の確認はauto modeが拒否(回避しない)。
- テストの知見: プレビュー中にEscを押すと終了する/公開成功トーストがボタンに被る(消してから押す)/定義反映直後の1回目クリックは空振りすることがある/アプリのデータ行上限は2000(設定済み)。
Next: (1)本人が「許可」→公開版を確認(9229に同意タブ) (2)AI取り込みの方式を本人が選択: A=aiconにPower Automate Premium(月¥2,248・税別・年払い)+クレジット確認 / B=会社Mac常駐スクリプト+Dify(無料) / C=90日試用で先に試す (3)通知(Teams1日2回)・リマインド。

## 2026-11-30(会社Mac 続き30) — Dify API+HTTPアクション案の確認
Status: in_progress(本人の確認・判断待ち)
What:
- Copilot回答「HTTPアクションでDify APIを呼べる」を確認。技術的には可。ただしHTTPはプレミアム扱いで、aicon(premium=false)の現ライセンスでは使えない見込み(組み込みHTTPがプレミアムと明記した公式文は今回未取得)。
- 利点: Premium+DifyならAI Builderクレジット不要。ボタン起動(インスタント)は実行者全員にPremiumが要るため、ファイル追加などの自動トリガーにしてaiconのみで済ませる。
- api.dj-dify.dentsu.jp は公開DNS(AWS ALB)。社内NWから直接401応答。社外(=Power Automateのクラウド)から届くかは未確認。
Next: 本人が携帯回線で https://api.dj-dify.dentsu.jp/v1/info を開いて確認→方式選択(Premium+Dify / 会社Mac常駐+Dify / 90日試用)。公開版の同意「許可」も未了。

## 2026-11-30(会社Mac 続き31) — 入力画面の見直し+キャンペーン期間+JCI突き合わせを公開
Status: done(公開済み。公開版は新版の同意ダイアログ(本人「許可」)後に表示確認)
What: 本人指示=AI取込は次フェーズ(手入力、ブリーフ添付は残す)。FB一式(README末尾)を gen_v4.py で反映、SP列 CampaignStart/End 追加、JCIの未記録4項目+完了日を自動記録。プレビューで新規保存→SP値確認→テスト削除(案件477/月別278)。保存→公開(Studioの公開はplaywrightの実クリック=v3_tools/pub.js。DOM click()では効かない)。データ定義の最新化=左端「データ」→「案件 に対するその他のオプション」→最新の情報に更新。
知見: Power Fxは "" <> Blank() がtrue(未保存判定は両辺 & "")。プルダウン(ModernCombobox)のSizeはpx、classicはpt。
Next: 本人確認=①記入者の初期値をログイン者にした(JCIの担当駐在員名列に出る) ②GBC貢献度は0固定でよいか。残=通知(Teams1日2回)・リマインド、ブリーフAI読取(次フェーズ)。

## 2026-11-30(続き32) UIフィードバック2回目 — Status: in progress
- 依頼: 一覧のIDを小さく / 拠点・国の後ろの長文削除し「社内担当者の拠点・国」/ 連絡の行間を詰め、編集・削除ボタン / 「過去のコメント」表示を削除 / 金額に桁区切り。
- 生成器: powerapps_gen/gen_v5.py(入力v4_base)。n_gal=可変高さ版。可変高さが効かない場合の確実版(固定行高=最長の連絡に合わせる、m_gal)は scratchpad/t5/gen_v5_fixed.py。
- 教訓: 一覧を作り直すときは子の部品名も新しくする(使い回すとプロパティが反映されない)。Studioタブを page.close で閉じると編集ロックが残り「読み取り専用」になる→しばらく待つ。
- プレビュー確認済み: 桁区切り・保存、連絡の送信/削除。未確認: 編集ボタン。
- 残り: 反映→確認→公開 / テスト案件D-001525(件名【テスト】桁区切りと連絡の確認)と関連行の削除 / D-001522の拠点・国の長文値を消去(元値「(選択式にする) 左のブロックは登録者情報。右の2つのブロックはブリーフ概要。ログインした人の情報がプリセットで入るのが良い。」) / powerapps_yaml更新(旧は_oldへ) / README追記。未公開。

## 2026-11-30(続き33) UIフィードバック2回目を公開 — Status: done
- 16:51公開。内容はプロジェクトREADME末尾。プレビューで編集/削除/桁区切り/未保存確認を確認。
- テスト案件D-001525は削除。D-001522(利用者のテスト)の拠点・国の長文値を消去(元値は続き32)。連絡6件は残っている。
- 行の高さは「その案件で一番長い連絡」に合わせる方式(最大5行)。未確認: 公開版の実画面、Excel出力。

## 2026-12-01(続き34) 公開版の確認事項2点が確定 — Status: done
- 本人回答: 記入者の初期値=ログイン者の名前でよい / GBC貢献度は新規0固定、入力欄は不要。
- 公開版yamlで確認: どちらも実装済み(DealScreen f_Expat の Default、新規保存時に0を記録、アプリに貢献度の入力欄なし)。アプリ変更・再公開なし。
- 参考: scripts/setup_views_forms.js で整形したSharePoint標準フォームの区分には AttribRatio が含まれる(未変更。外すかは本人判断)。
- 残り: 通知(Teams1日2回)・リマインド、ブリーフAI読取(次フェーズ)、Excel出力の確認。

## 2026-12-01(続き35) dentsu.comサービスアカウント申請の入力 — Status: in progress(本人の確認・送信待ち)
- 経緯: 代表アカウント aicon@dentsu.com の依頼に、Global RDS ダニアルさんが「共有アカウントは不可、サービスアカウントなら可」と回答(Teams 12/1)。
- ServiceNow「サービス アカウント」フォーム(sys_id=c45acfe7db9ef810792be76405961961)を会社Mac 9226で入力。**未送信**、タブは開いたまま。
- 入力値: ユーザー名 dan_gbccrm_svc / 無期限 / 対話型ログイン=はい / MFAバイパス=いいえ / ロボット=いいえ / データ=ファイル・テキスト / 機能=読取・書込・メール送信・トリガー / 保管=Vault service(場所は未定と記載) / パスワード長制限=いいえ / データ所有者・事業主=山田啓太さん(仮置き、本人確認要)。
- 未入力: 年次レビュー同意チェック、Approval Acknowledgement(本人が押す)→「今すぐ注文」。
- 注意: 承認されても名前は aicon@dentsu.com ではない。M365ライセンス(費用の可能性)は補足事項で質問した。

## 2026-12-01 質問対応: 添付・データの保存先
サイトDentsuCRM_GBCのSharePointリスト(添付は案件リストのアイテム添付)、Excel出力はドキュメント直下、と回答(ローカルのコード・README確認のみ、SP実画面は未確認)。変更なし。Status: done

## 2026-12-01(続き36) 申請文の和訳と「co.jpと同じことができるか」を回答 — Status: in progress(本人の確認・送信待ち)
- 回答: 機能面はライセンスと対話型ログインが認められれば可能な見込みだが未確認。dentsu.com側のテナント・ライセンス・外部ユーザー(co.jp)共有・移行(サイト/アプリ/フローは作り直しか移行)をIMに確認要。申請は未送信。

## 2026-12-01(続き35) 通信欄(D-001526の連絡ID16〜29)の14件を反映中 — Status: in progress
- 本人回答: 日付=欄は空欄のままカレンダーだけ今日 / 矢野さん ken.yano@dentsu.co.jp=利用者(サイト「DentsuCRM_GBC メンバー」+アプリ共有)+事務局(設定 HqUsers に追加) / 変更通知=メール毎朝9時JST(入力者+事務局、まずaicon宛テスト、本番開始は確認後)。
- 生成器 powerapps_gen/gen_v6.py(入力 v4_base)。Studio(9229)へcompile反映済み(エラー0・未保存確定/未公開)。作業フォルダ=session scratchpad/w(v3_toolsのコピー+drv.py)。
- 反映内容: GBC側責任者・競合Agency名を非表示/登録者と登録日2行/一覧アラート+カウントダウン/フェーズNew廃止(既定=仕掛中。SF取込は build_import_csv が新規をNewにするので変更不要)/地域で市場を絞る/リードAgency=6ブランド+その他/電通獲得時に獲得社名を自動/Tab順=列の入れ物ctCol1-3。
- プレビュー確認済: カウントダウン、市場の絞り込み、Lead選択、獲得社名の自動表示。
- 残り: テスト案件で保存確認→削除(現在件数478=増えていない)、カレンダー初期月の確認、Studio保存→公開(v3_tools/pub.js)→公開版でTab順確認(プレビューはプルダウンがtabindex=-1)、powerapps_yaml更新(旧は_old)+README追記、添付をID別フォルダへコピーするフロー、日次通知フロー、矢野さん権限。
- 通信欄の「拠点側が書くと『拠点 氏名』か」=はい(HqUsers以外は発信元=拠点)。

## 2026-12-01 SharePointサイト整備
トップページ・左メニュー・添付ビューを作成(詳細はDentsuCRM_GBC/README)。文字とリンクはブラウザで確認、見た目の画像確認は未実施(Dify接続不可)。未対応: update_fx.jsが9228接続のまま(会社Macは9229に変更されたので失敗している可能性、ログに接続失敗)。テスト出力のExcel/CSV 28件がドキュメント直下に残置。Status: done

## 2026-12-01(続き) ビジュアル版・為替修正・テスト出力削除
完了。詳細はDentsuCRM_GBC/README。添付のOneDrive同期はリスト添付では不可→ドキュメントライブラリへのコピーフロー案を提示し本人の判断待ち。Status: done

## 2026-12-01(続き37) 通信欄反映を公開(14:11) — Status: in progress
- 公開版で確認: 新版配信、Tab順(①②④は列ごと上から下)、登録者2行。テスト案件D-001527は削除済み。yaml更新・README追記済み。
- 残り: (1)③のTab順でf_LeadSelがf_Bpの後になる(Y座標は正しい。部品名を変えて作り直す等を試す) (2)添付を案件IDフォルダへコピーするフロー(別チャットでも同じ案を提示し判断待ち。回答はここの依頼=反映する。二重作成に注意) (3)日次通知フロー(メール9時JST、aicon宛テスト→開始は本人確認) (4)矢野さん権限(承認済み: メンバー+アプリ共有+HqUsers)。
- 質問「為替の無料API」: 既にopen.er-api.com(キー不要)を使用。失敗原因は9228停止。今日別チャットが9229へ直し14:15に18通貨登録成功。

## 2026-12-01(続き38) 残り4件+競合名の自動入力 — Status: done(本番開始は本人待ち)
- 完了: ③Tab順/競合名自動入力を公開14:42(gen_v7)。添付保管ライブラリ「案件添付保管」(事務局のみ)+フロー添付コピー、会社MacへOneDrive同期。日次通知フロー(9時、aicon+中村に固定、テスト受信確認)。矢野さん権限一式。詳細はDentsuCRM_GBC/README末尾。
- 確認待ち: ①事務局=aicon・中村・矢野でよいか(新保さん・山本さん・岩田さんは添付保管を見られない) ②競合名が空の既存約120件を一括で埋めるか ③本番開始日(宛先切替と入力者配信の実装が必要)。
- 以前からの残り: ブリーフAI読取(次フェーズ)、Excel出力の確認、dentsu.comサービスアカウント申請の送信(本人)。

## 2026-12-01(続き39) 事務局に新保さん・山本高之さん・岩田正樹さんを追加 — Status: done(本番開始は本人待ち)
- SPグループ「事務局」(id16)と設定HqUsersに追加し再読込で確認。サイトメンバー・アプリ共有は元から付与済み。
- 本人指示: 過去の案件(競合名の空欄約120件)はまだ触らない。
- 残り: 本番開始日(通知の宛先を事務局へ+【テスト】外し+入力者配信の実装)、ブリーフAI読取、Excel出力の確認、dentsu.comサービスアカウント申請の送信(本人)。

## 2026-12-01(続き40) 岩田さん・山本さん宛の更新案内文を下書き(チャットに提示、未送信) — Status: done
- アプリ/サイト/ダッシュボード/添付保管のURL入り。2名はPBIワークスペースViewer付与済みを確認(RLSは未確認)。

## 2026-12-01(続き41) SharePoint左メニューを非表示 — Status: done
- QuickLaunchEnabled true→false。

## 2026-12-02(続き42) 新保さんのアクセス確認 — Status: done
- 新保(yasufumi.shinpo): SPメンバー+事務局、PowerApps CanView、PBIワークスペースViewer。PBI RLS定義あり(担当者のみ/全件)。代理実行(executeQueries impersonate)で新保・山本・岩田とも案件478件(全件)取得=開ける。アプリの画面表示そのものは未確認(本人ログインが必要)。
