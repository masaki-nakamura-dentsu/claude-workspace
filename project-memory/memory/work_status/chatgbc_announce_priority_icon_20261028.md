# ChatGBC告知メール改訂・出力優先順位修正・アイコン

## 2026-10-28
Status: pending
What: (1)告知メール改訂(下記方針)。(2)SKILL_20261028/SKILL_Dify_for_paste_20261028作成(優先順位rule 9追加・CCS補助化)、反映は未実施(CDPボット停止中)。(3)ChatGBC_icon作成(ライン束G、SVG/PNG)。
Next: ボット起動後に chatgpt_skill.js push / dify_prompt.js --test → 本人確認 → --publish。改称は指示待ち。

## 2026-10-28 午前(続き)
Status: pending
What: 優先順位(事例+URL→駐在員等→CHECKLIST→CCS/BP/クレデン)を中村さんがOK。Difyアクセス権を調査中(コンソールはOkta SSOのみ、中村さんがログインした後に再確認)。アイコンはライン間隔が近く見分けにくい→ChatGPTのロゴの太いリボン風を参考に、ChatGPT画像生成でGに作り直す方針。
Next: ①Dify アプリのWebApp公開範囲(access-mode)確認 ②アイコン再作成(ChatGPT画像生成、9226のchatgpt.comタブ使用) ③SKILL_20261028をボット経由でSkill/Difyへ反映(Dify下書きテスト→本人確認→公開)。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 午前(続き2)
Status: pending
What: Difyアクセス権を確認=access_mode private、許可はGBC部署14グループ(出向海外59含む)+中村さんのみ。「dentsu.co.jpなら誰でも」は誤り。広げるかは中村さん判断(権限変更)。アイコンはChatGPTロゴ参考で3案をChatGPT生成(gen_chatgbc_icon.js、ChatGBC_icon/ChatGBC_icon_chatgpt_A/B/C.png)。
Next: 案を見て選定→SKILL_20261028反映(ボット9226経由)。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 午前(続き3)
Status: in_progress
What: (1)アイコン再作成済み: ChatGBC_icon/ChatGBC_icon_thick5_*_20261028.(svg|png)(5本・線幅26、本命)と thick4(4本・線幅32)。生成は元SVGの11本から補間。(2)Euromonitor目録 GBC-Knowledge/generate_euromonitor_index.py → output/euromonitor_20261028/euromonitor_archive_index.md(約101KB)。CCSと同格の副次ブロック(rule D)としてSKILL_20261028_01.md / SKILL_Dify_for_paste_20261028_01.md に反映。(3)ChatGPT Skill へ push 済み(version 176、目録+指示文とも照合一致。ただし safety=blocked と表示、要確認)。(4)Dify は未反映: 目録用ナレッジ新規作成+検索ノード配線+指示文差し替え+テスト、公開は本人確認後。
並行依頼A: QBR スライド18(JCI)を近藤さんTeamsデータで更新 → Teamsから JCI_data_20261027.xlsx をscratchpadにDL済み(1-9月/Client/Market の3シート)。スライド18の図8はWMF画像(Excel貼付)で変換待ち。
並行依頼B(局内AI勉強会シート修正)は、本人が別チャット宛の誤送信と訂正→対応不要(取消)。
Next: Dify反映 / スライド18更新。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」(スライド18は「QBR_2026Q3スライド18(JCI)の続き。同work_statusを読んで」)
追記(スライド18): 図8のWMFはsoffice/qlmanageで描画できず(ハング、pkill済み)。Kondoデータ(1-9月シート)は Actual(1-9月)/Secured(10-12月)/Gap のみで、Budget系列が無く、旧図の中身が未確認 → 本人に旧図の構成と更新方法を質問する。

## 2026-10-28 午前(続き4)
Status: in_progress
What: アイコンは thick4(4本・線幅32)を採用に決定。他案は候補フォルダに保管。スライド18(近藤さんJCI)は別チャット案件のため本チャットでは忘れる(並行依頼A取消)。ChatGPT Skill(version176は反映済み)とDifyを更新する。safety=blockedは本人画面では出ていない。出たら本人に見せて本人が操作。
Next: アイコン整理→Dify(KB作成+配線+指示文差替+テスト、公開は確認後)。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 午前(続き5)
Status: in_progress
What: アイコン整理済み(GPT作業/ChatGBC_icon/採用=thick4、候補案=その他)。Dify: KB euromonitor_archive_index=771a067b-d652-426f-b823-2176df68a93f を作成(105セグメント、サイズ照合OK)。tools/dify_wire_euromonitor_node.js で検索ノード1792200000005を配線(コード実行ノードは変数l追加、BP/クレデン/Euromonitorを1要素に集約)。指示文SKILL_Dify_for_paste_20261028_01.mdを下書きに適用済み(未公開)。
問題: 下書き/公開版とも「検索語の言い換え」LLMがVertexプラグインエラー(Messages.create() unexpected keyword 'temperature')。下書きでtemperatureを4ノードから削除(元値: 1789201851613=0.2, 1789217537282=0.7, 1789217622601=0.7, 1793000000012=0.1)。公開版は未変更(公開すると反映される)。
Next: 下書きテスト結果確認→本人に公開可否確認。

## 2026-10-28 午前(続き6)
Status: in_progress
What: Dify下書きテストOK(インドネシア化粧品/タイ自動車の2問とも回答5,700〜6,200字、Euromonitorアーカイブ枠が出力、CCSの前後に正しく配置、数値なし)。temperature削除で言い換えノードのエラー解消。公開は本人確認待ち(--publish "公開名")。
Next: 本人OK後 dify_prompt.js --publish。

## 2026-10-28 午前(続き7)
Status: in_progress
What: 本人指示「Euromonitorを出すときは参照URLも表示」。発見: 目録の保管場所URL(Euromonitorアーカイブ_20261023)は無効、SharePoint実体は Euromonitor_20261023(02_Country_Report/<産業>/、03_Briefing、04_Opinion、05_Global、06_Local/{html,txt})。generate_euromonitor_index.py を修正(Country Report=産業フォルダURL、Briefing/Opinion/Global=PDF直URL、Local=txtフォルダURL、全体フォルダURL)→199KB。SKILL_20261028_02.md / SKILL_Dify_for_paste_20261028_02.md(各報告にカタログのURLを必ず付ける、URL自作禁止、旧URL禁止)。ChatGPT Skill push済み(version 178、照合一致)。Dify: KB差替え済み(213セグメント)、指示文を下書き適用、テスト中(scratchpad/dify_test2.log)。公開は本人確認待ち。

## 2026-10-28 午前(続き8)
Status: in_progress
What: Dify下書き再テストOK(インドネシア化粧品=産業フォルダURL4件+全体URL、プロテイン=Briefing/Opinion PDF直URL3件)。軽微: プロテイン回答の「全体フォルダ」URLをモデルが短縮形(Tool/21/Euromonitor_20261023)に変えた。公開は本人確認待ち。

## 2026-10-28 午前(続き9)
Status: in_progress
What: 本人「書き換わったURLも生死確認、必要な情報に直リンク」。短縮URL(Tool/21/Euromonitor_20261023)は開けることを画面で確認。目録を全件直リンク化(Country Report=国別PDF、Briefing/Opinion/Global=PDF、Local=txt、産業フォルダ・全体フォルダ併記)717KB。URL2,910件をHEADで全件<400確認、SharePoint実在3701件照合(NFC/NFD差は130件→NFCに統一)。ChatGPT Skill version 180(目録・指示文SKILL_20261028_03とも一致)。Dify KB差替え中(バックグラウンド)、完了後に dify_prompt.js --prompt SKILL_Dify_for_paste_20261028_03.md --test で再テスト。公開は本人確認待ち。

## 2026-10-28 午前(続き10)
Status: in_progress
What: Dify KB差替え完了(717,450B一致、791セグメント)。次: 指示文_03を下書き適用し再テスト→本人に公開確認。

## 2026-10-28 午前(続き11)
Status: in_progress
What: Dify再テスト(_03)で、インドネシア回答が産業フォルダ+「確認要」に落ちた(国別行が検索で取れず)。国別行を「Country Report | <産業> in <国> | 月 | URL」に自己完結化(774KB)、指示文_04。ChatGPT Skill push済み(照合結果は直前出力)。Dify: KB差替え→_04適用→再テストをバックグラウンド実行中(scratchpad/kbrep.log, dify_test4.log)。公開は本人確認待ち。

## 2026-10-28 午前(続き12)
Status: in_progress
What: _04テストで国別直リンクは出たがSkin Care in IndonesiaのURL日付をモデルが誤記(20260521→20260512、リンク死)。指示文_05(URLは一字一句コピー、自己照合、不確かならフォルダURL、レポート内容の説明禁止)をChatGPT push+Dify下書き適用、再テスト中(dify_test5.log)。ChatGPT側はLLMの写し間違いが残る可能性あり。公開は本人確認待ち。

## 2026-10-28 午前(続き13)
Status: in_progress
What: 指示文_05でもDifyのインドネシア回答で Skin Care in Indonesia のURL日付を 20260512 と誤記(正:20260521)。LLMの系統的な写し間違い。指示文では直らない。対策案: Difyの回答前にコードノードを挟み、回答中のEuromonitor URLが検索結果(変数l)に無ければ、同じファイル名末尾(日付以降)を持つ検索結果内のURLに置換する。ChatGPT側は後処理不可、写し間違いの可能性が残る(日付8桁を避ける別方式も検討)。Dify公開は未実施・本人確認待ち。ChatGPT Skillはversion180以降の最新(指示文_05)。
Next: 本人に対策案(コードノードで自動補正)の可否を確認 → 実装 → 全URL照合テスト → 公開確認。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 午後
Status: in_progress
What: 本人質問「パートごとに生成→文字列連結にすればブレは減るか」。回答=形式・長さのブレは減るが、URL写し間違いは直らない(LLMが書き写す限り残る)。全体分割は3倍コスト・優先順位ルール(横断)が崩れるため見送り、URLだけ機械的に補正する方式を採用。実装: tools/dify_wire_euromonitor_urlfix.js で Dify に「Euromonitor URL補正」コードノード(1792200000006)を llm→answer の間に追加(回答ノードは補正後textを出力)。回答中のレポートファイルURL(.pdf/.txt/.html)が検索結果の目録に無ければ、日付8桁を除いた同名ファイルのURLに置換、同名が無ければ同フォルダURLへ、フォルダURL等は触らない。あいまい一致(別レポートへの誤置換)は危険なため廃止。単体テスト(日付誤り→置換、同名なし→フォルダ、India等は不変)OK、実機テスト(インドネシア化粧品/スキンケア)でエラーなし・既存URL不変。下書きのみ、公開は未実施。
Next: 本人に公開可否を確認 → dify_prompt.js --publish。ChatGPT側は後処理不可(指示文_05のまま)。

## 2026-10-28 午後(続き)
Status: done (Dify公開分)
What: 本人OKでDify公開(公開名「Euromonitor URL補正」、HTTP 200)。公開内容=Euromonitor KB+検索ノード+指示文_05+URL補正コードノード+temperature削除。初回は一時的にCDP接続が切れ、再試行で成功。
Next: 残りは告知メール改訂の最終確認のみ(必要なら)。ChatGPT側は写し間違い可能性が残る。

## 2026-10-28 午後(続き2)
Status: in_progress
What: (1)ChatGPT: 本人指摘「事例・関連部署リンクが出ない(Acecookブリーフ検討)」。文字数制限は既に撤廃済み。SKILL_20261028_06.md に Always-on #6「必須の回答骨子(結論→本体→社内リソース・確認事項: 類似事例表+URL/駐在員/エキスパート/関連部署/ツール/CHECKLIST→副次枠)＋送信前セルフチェック」を追加。ChatGPT Skill へ push 済み(version186、指示文一致、CDP_PORT=9226で実行。9224は停止中)。効果は本人の再テスト待ち。(2)Dify: docx添付でエラー(Unsupported document type docx)。原因=メインLLM(llm)の memory.query_prompt_template に {{#sys.files#}} があり、Claudeにdocxが直送されていた。'{{#sys.query#}}'のみに修正(本文はテキスト抽出ノード経由で届く)、下書き適用・通常質問テストOK。**公開は未実施**(本人の公開OKを再取得する: dify_prompt.js --publish "docx添付エラー修正")。
Next: 本人OK後に公開 → 同ブリーフで再テスト。

## 2026-10-28 午後(続き3)
Status: in_progress
What: 本人の公開OKを得て、Dify「docx添付エラー修正」を公開(sys.files削除)。ChatGPT Skillはversion186(必須回答骨子#6追加)。
Next: 本人が同Acecookブリーフで Dify(docx添付)とChatGPTを再テスト。ChatGPTで事例が出なければ切り分け。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 夕方
Status: in_progress
What: 本人フィードバック(Acecookブリーフ再テスト)で3点修正。(1)クレデンK節の「使うなら主に/活用推奨スライド」(スライド番号推奨・Copilot貼付文)を削除(両版)。(2)末尾の「PPTX形式でも作成しますか？」を禁止(Always-on #7＋Closing offers)。(3)CASE IDだけの記載を禁止し案件名+URLに(表のID列廃止、本文・担当者欄の「CASE 6214」等も禁止)。SKILL_20261028_07.md / SKILL_Dify_for_paste_20261028_06.md。ChatGPT Skill push済み(照合一致、保存時にタイムアウト500が一度出たが再pushで一致)。Dify下書き適用・2問テストOK(CASE ID・PPTX確認文・クレデン推奨スライドなし)。**Dify公開は未実施**(本人OK待ち: dify_prompt.js --publish "ID表記とPPTX確認文の削除")。
Next: 本人OK後にDify公開 → 再テスト。

## 2026-10-28 夕方(続き)
Status: done (Dify公開分)
What: 本人OKでDify公開(公開名「ID表記とPPTX確認文の削除」、HTTP 200)。指示文=SKILL_Dify_for_paste_20261028_06.md。
Next: 本人がDify/ChatGPTで再テスト。

## 2026-10-28 夜
Status: in_progress
What: ChatGPT/Dify再テスト結果=概ね良好(ChatGPTはEuromonitor節にURLなし→要対処、Dify良好)。本人依頼「Euromonitor Local Company ProfileのtxtをAI/人が読みやすく整形」。GBC-Knowledge/format_euromonitor_local_txt.py を作成、905件を 06_Local_Company_Profile/txt_整形_20261028/*.md に出力(別名保存、元txtは未変更)。txtにはチャート軸ラベルとKPI・カテゴリ売上・浸透率・ブランドシェアしか数値がなく、時系列/Top5の値はhtmlのSVG図形のみ(数値の推定はしない方針)。SharePointへの置換/追加アップロードは未実施(共有領域のため本人確認)。
Next: 本人が出来を確認→SharePoint追加・目録URLをmd版に差替えるか判断。ChatGPTのEuromonitor URL欠落は別途対処。

## 2026-10-28 夜(続き)
Status: done
What: 本人指示「Euromonitor Local Company ProfileはHTML版へ全部誘導」。generate_euromonitor_index.py をHTML URL(fmt=='HTML')に変更し目録再生成(775,772B、905件のhtml実在照合OK)。00_はじめに.txt(html=標準/txt=補助)と01_索引.xlsx(備考)を修正、旧版は アップロード準備_20261026/_改訂前_20261028/ に退避。SharePoint(OneDrive同期 Tool/21/Euromonitor_20261023/)の00_はじめに.txt・01_索引.xlsxを上書きアップロード。ChatGPT Skill version194(目録+指示文SKILL_20261028_08、照合一致)。Dify: KB差替え(868セグメント)+指示文SKILL_Dify_for_paste_20261028_07を適用、2問テストOK(HTMLリンクのみ)、公開「Euromonitor HTML版へ誘導」。txt_整形md版はSharePoint未アップロードのまま(HTML標準化で不要)。

## 2026-10-28 夜(続き2)
Status: done(OneDrive同期完了の目視確認のみ未了)
What: 本人指摘「SharePointでLCPのHTMLを開くとCookie表示が消えず、グラフも崩れる」。原因=Passportからのページ保存HTMLで、OneTrustのCookieバナーDOMが残り、グラフ用CSS(/bundles/…, 要ログイン)が読めず折れ線がfill黒になる等。対処: GBC-Knowledge/clean_euromonitor_lcp_html.py(+euromonitor_lcp_ui.css)でCookie/ナビ/フッター/ボタン/外部link/script/<base>を除去、折れ線fill:none等を追加。ログイン中subscriberJwtを含むcontext属性も除去(共有領域への露出防止)。元データ LCP_テキスト/ から905件全て再生成し、準備フォルダ html/ とOneDrive同期(Tool/21/Euromonitor_20261023/06_Local_Company_Profile/html/)へ同名上書き。Acecook Vietnam・Asicsでローカルレンダリング確認(グラフ正常、Cookie無し)。
Next: 本人がSharePointで同URLを開いて確認(同期反映に数分〜)。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-28 夜(続き3)
Status: in_progress
What: 本人指示でChatGPT Skill(Agency OS)をDify公開範囲の名簿と同じ人に共有。Dify名簿=console API /enterprise/webapp/app/subjects(14グループ)+/subject/search?groupId=…&pageNumber&resultsPerPage で146名(重複除外)。ChatGPT側は /backend-api/accounts/<acc>/users でWS全員(2880)を取得しメール突合→52名がWS内(28は共有済み、24を今回 POST /hazelnuts/<id>/share {targets:[{principal_type:user,principal_id:account_user_id}]} で追加、全員success)。94名はChatGPTワークスペースに存在せず共有不可(名前一致もなし)。一覧 GBC-Knowledge/output/chatgbc_access_20261028/dify_roster_chatgpt_status_20261028.csv。方針: 告知はDify=GBC局員と駐在員なら誰でも、ChatGPT=事前に権限付与(本人が実施)後に https://chatgpt.com/skills?skill_id=6a8e694f429c81b8a9544812b9b8f080 でインストールボタン。例の並びは「ブリーフ→提案」を先頭、その後に他用途。
Next: 告知メール本文の改訂(例の順序)。ワークスペース外94名のChatGPT利用可否は本人判断(Dify案内で足りるか)。

## 2026-10-29
Status: in_progress
What: 改称実施。(1)ChatGPT Skill: display_name=ChatGBC(内部name gbc-ai-agency は共有済みのため変更不可=HazelnutNameImmutable)、short_description・brand_color #FFFFFF・assets/icon.svg=採用 thick4 black_on_white(背景矩形つき。初回は私の加工で矩形サイズが消え透明に見えた→修正)、SKILL.md内の Agency OS→ChatGBC。version200、他ファイル不変を照合済み。ローカル指示文 SKILL_20261029.md(=live一致)/SKILL_Dify_for_paste_20261029.md を作成(次回pushで名前が戻らないよう、以後これを基準)。バックアップ=scratchpad skill_pre_rename(v195)。(2)Dify: アプリ名・サイトtitle=ChatGBC、アイコン=thick4 black_on_white PNG(upload id a70b97ad…)、説明文変更。公開版に即反映済み。(3)Dify指示文の「Agency OS」表記→ChatGBC は下書きに適用・テストOK、**公開は未実施**(本人OK待ち: dify_prompt.js --publish)。
Next: 本人確認(ChatGPTで @chatgbc が呼べるか、アイコン表示)→Dify指示文公開→告知メール確定。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-29(続き)
Status: in_progress
What: 本人がアイコン確認OK。Dify指示文(Agency OS→ChatGBC、SKILL_Dify_for_paste_20261029.md)を公開(公開名「Agency OS表記をChatGBCへ」)。
Next: ChatGPTで @chatgbc が呼べるか確認→告知メール確定。

## 2026-10-29(続き2)
Status: in_progress
What: 本人「ChatGPTで@chatgbc呼べた」。未付与94名を再検索(共有ダイアログと同じ GET /backend-api/accounts/<acc>/users?query=、メール全体/ローカル部/漢字/ローマ字姓名/逆順の7種前後×94名)。ワークスペース全員(2880)にも再突合。結果=メール完全一致も漢字名一致も0件(あいまいヒットは別人のみ)。共有は追加せず。告知メール草稿の「すでに権限を付与しています」は事実と合わない(94名は未付与)→修正案を本人に提示。
Next: 本人判断(ワークスペース外はDify案内/後日再検索)。再検索スクリプト=scratchpad search.js(miss.json,roster.csv)。

## 2026-10-29(続き3)
Status: in_progress
What: ChatGPTで中/高思考時に「接続が途切れました」。Instantは途切れないがPPTXが電通フォーマットにならない。本人案=最初に項目メニュー→番号選択→回答を採用。Always-on #8「段階提供」を追加(1回目=メニューのみ、2回目以降=選択分、「全部」=2–3回分割、具体的質問/追従/PPTXはメニュー省略)。GPT作業/SKILL_20261029_01.md、ChatGPT Skill version202に反映(指示文一致、push前バックアップ=scratchpad pre_staged v201)。Difyは変更なし。
Next: 本人が中程度で同ブリーフを再テスト→途切れ/メニュー挙動確認。告知メールに「中程度＋最初に項目一覧が出る」を追記。

## 2026-10-29(続き4)
Status: in_progress
What: Acecook/Manulifeブリーフで再テスト→メニューは出たが、類似事例1回答でチャットが「長さの上限」に到達(途切れとは別問題。原因=毎ターン全バケット横断検索でコンテキストを消費)。SKILL_20261029_02.md を ChatGPT Skill へ push(指示文一致): メニュー順固定=1戦略・クリエイティブ提案/2市場・競合分析/3類似事例/4駐在員・エキスパート/5関連部署・ツール/6実行計画・CHECKLIST、「全部」=(a)1+2/(b)3+4/(c)5+6の3分割、検索は選択番号のバケットのみ・1バケット2–3回・既出再検索禁止(コンテキスト予算)。
Next: 本人が再テスト(長さ上限が出るまでのターン数)。出るなら SKILL.md(約78KB)自体の縮小を検討。

## 2026-10-29(続き5)
Status: in_progress
What: 本人再テスト「上手くいっている」。要望=番号回答の後に「他に知りたいことありますか？」で未回答項目のメニューを再提示。SKILL_20261029_03.md を push(指示文一致): Turn2+の末尾に未配信項目を元の番号・順で再掲、全項目配信済みなら省略、「全部」途中は「続き」行、PPTX提案は禁止のまま。
Next: 告知メール確定(中程度の思考レベル＋最初に項目一覧が出る＋番号か「全部」で回答、長くなったら新チャット)。再テスト結果待ち。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-29(続き6)
Status: in_progress
What: 本人「この方式は使いやすい。Difyも同じに。ChatGPTは番号回答後の再提示にPPTX出力を選択肢に」。(1)ChatGPT: SKILL_20261029_04.md を push(version208、指示文一致、バックアップ=scratchpad pre_v202=v207)。再提示ブロック末尾に `P. これまでの内容をPPTXに出力しますか？`、初回メニューには出さない、全配信済みなら省略、Pで電通テンプレPPTX(#7の唯一の例外)。(2)Dify下書き: SKILL_Dify_for_paste_20261029_01.md(#8段階提供、P選択肢なし)適用。「検索語の言い換え」ノード(1789201851613)に会話履歴memory(window6)＋番号→検索語ヒント追加。メインLLM末尾の「必ずPPTX確認文」指示を削除(PPTX依頼時の手順のみ残す)。編集スクリプト=scratchpad dify_stage_edit.js, テスト=dify_multi.js。
問題: Difyコンソールが502で3ターンテスト(ブリーフ→3→1)未実施。公開未実施。
Next: コンソール復旧後に dify_multi.js でテスト→本人に公開可否確認(dify_prompt.js --publish)。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-29(続き7)
Status: in_progress
What: Dify 3ターンテスト(ブリーフ→3→1)OK(メニュー→事例5件URL付き→戦略3方向、末尾に未配信項目再掲、PPTX確認文なし)。本人OKでDify公開(公開名「段階提供(番号選択)へ変更」)。
Next: 告知メール確定(ChatGPT=Pで電通PPTX、Dify=PPTXなし)。

## 2026-10-29(続き8)
Status: in_progress
What: Dify「1だけ」で全部出る問題(優先順位rule9等の必須ブロックが段階提供に勝った)→ SKILL_Dify_for_paste_20261029_02.md(選択番号以外は出力禁止の上書き＋Turn2+で添付読めない発言禁止)。テストOK(1のみ、事例表/駐在員/CHECKLIST無し)。本人OKで公開「選択番号のみ出力に修正」。ChatGPT版は同種の混入が出たら同様に上書きを入れる。
Next: 告知メール確定。

## 2026-10-29(続き9)
Status: in_progress
What: ChatGPT版で事例にURLが出ない(SEIKO例: case_expert_indexの案件名だけ並べ「URL未照合」)。原因=項目3の検索が担当者索引止まり。SKILL_20261029_05.md を push(指示文一致): 事例は cases_*/knowledge/dentsudot/lovethework のみ、索引は出典にしない、索引で名前だけ当たったら cases_* を最大3回検索してURL取得、取れない行のみ「出典URL未掲載」、全行にURLか未掲載を明記。本人の再テスト待ち。

## 2026-10-29(続き10)
Status: done
What: 告知メール更新=報告・説明資料/ChatGBC_告知メール_20261029.md(Instantで可・電通PPTXまで出力、PPTX化はChatGPT版のみ、操作説明は省略、「中程度以上」を削除)。

## 2026-10-29(続き11)
Status: in_progress
What: 本人確認: 駐在員はChatGPT契約なし→付与不可は想定内でOK。告知メールの「インストールすれば関連質問で自動起動」は未検証の記述。Skillのdescriptionに依存(実機で@なしの質問が起動するか未確認)。
Next: 自動起動を本人が@なしで試して確認→事実なら残す、未確認なら文言を「@chatgbcで確実に起動」中心に修正。
再開時の一文: 「ChatGBCの続き。work_status/chatgbc_announce_priority_icon_20261028 を読んで」

## 2026-10-29(続き12)
Status: done
What: 告知メールを「@chatgbc」中心に改訂(自動起動の未検証記述を削除、手順=インストール→冒頭に@chatgbc→番号か「全部」、例文にも@chatgbcを付与)。報告・説明資料/ChatGBC_告知メール_20261029_01.md(旧版は残置)。

## 2026-10-29(続き13)
Status: done(本人の画面確認待ち)
What: 本人「ChatGPTのアイコンが反映されていない」。原因=chatgpt_skill.js push のたびにサーバー側が assets/icon.svg を自動生成アイコン(hierarchy等・420B)へ戻していた(v202〜以降の指示文push)。対処: thick4(13115B)+openai.yamlを再適用(v212)。tools/chatgpt_skill.js に icon.svg/openai.yaml を毎回同梱(tools/chatgbc_skill_fixed/)、short_description/brand_colorも送る、push後にicon_small=13115Bを表示。no-op pushで保持を確認(v216、icon_small 13115B)。
Next: 本人がChatGPTで表示確認(キャッシュで遅れる場合は再読込)。今後のpushはアイコンが13115Bか確認。

## 2026-11-02
Status: done
What: 告知送信先146名(BCC、クリップボードコピー済み)。ChatGPT未付与94名を再確認: WS全員2881名を再取得し、メール完全一致/ローカル部/氏名(漢字)で突合 → ヒット0件。共有は追加せず。
