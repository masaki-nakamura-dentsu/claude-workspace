---
name: proposal-type-library-20261110
description: マッキンゼー公開報告書(note うちた記事の7型)+博報堂受託報告書から「提案書の型ライブラリ」v1を作成。取得手順・制約・成果物の場所
metadata:
  type: project
---
Status: v1 done(博報堂追加反映済み) / マッキンゼー残り分は未取得

- 2026-11-10 依頼: Lilli型の仕組み→狙いは「提案書の品質を上げる型」。方針A(記事の7型・12種を土台)。博報堂の受託報告書も同時分析。
- 元記事: https://note.com/uchita_success/n/nfc53d1ef5f81 (有料部分は購入せず)
- 成果物: `Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/AI企画書審査エージェント開発/提案書の型ライブラリ/` に `提案書の型ライブラリ_v1_20261110.md` / `取得資料リスト.csv` / `サンプル目視分類.csv`。[[hakuhodo_proposal_analysis]] と同フォルダ。
- 取得20本(マッキンゼー13=経産12+国税庁1、博報堂7)。博報堂2本(000101/000023)は連続アクセス制限を空けて11/10追加取得済み。2020・2025年度の一覧は403(未公開か別名)で未取得。博報堂の調査系(000023)は見出し=結論文+グラフで、実証系より強いと判明。
- 手順メモ: METIはcurl/WebFetchが403。会社Mac共有ブラウザ9226に新規タブ→同一オリジンのfetchで取得(setDownloadBehavior不使用)。連続アクセスで202になるため8秒以上空ける。UA偽装などの回避は自動判定で拒否されるので行わない。年度別一覧 `meti_lib/report/{FY}FY/itakuichiran{FY}FY.pdf`(2021〜2024は取得可)から受託者名で抽出。
- 分類: テキスト無しの画像ページが約3割でルール分類は不可。番号付きコンタクトシート(PyMuPDF)を目視。会社MacからリモートOllamaは不達。
- 結果: 型分布は記事と同傾向(表33%)。博報堂は文章25%・グラフ8%でメッセージ見出しが弱い。
- 次: 追加取得、画像対応モデルで全ページ分類(個人Mac)、チェックリストをChatGBC/審査エージェントSkillへ組込。電通受託(000243, 000710)との比較も可能。
**How to apply**: METIをUA偽装などで回避しない。報告書は提案書そのものではない点を明記する。

## 2026-11-11 追記 Status: in_progress(研究フェーズ開始)
- 依頼: 言葉・レイアウト・ロジック・色・文字量を研究したい。博報堂が報告型なら参考薄。海外含め学習データを集めたい。
- 作成: `提案書の型ライブラリ/提案書ノウハウ研究計画_v1_20261111.md`(10軸の分析観点、資料5層、探し先、取得ルール)。
- 取得: Bain公開資料7本(UNC/Cloudfront 2本は403で除外)+国交省 企画書作成例1本 → `~/ProposalCorpus/raw/`(Dropbox外)。
- 調査で分かった点: 国の落札提案書は原則不開示。自治体は開示請求/公開意向申出書。World Bank OKR(CC BY)・BCGはcurl可、McKinseyはcurl不達、Effie米国サンプル頁404。
- 次: 環境省・内閣府等の受託報告書、World Bank/MGI/BCGのレポート、Effie無料PDF、ピッチデッキ。PyMuPDF未導入(会社Mac)→個人Macで集計。

## 2026-11-11 午前 収集作業(1〜4実行) Status: in_progress
- 使った経路: 会社Mac共有ブラウザ9226(新規タブ→同一オリジンfetch→タブ閉じ)。スクリプト=scratchpad `cdpfetch.mjs`(node24、CDP直、出力は `~/ProposalCorpus/raw/`)。ユーザー指示「ブラウザ経由で取れるものはブラウザ経由で」。
- 取得: MGI 3本(ブラウザ経由。mckinsey.comは`/~/media/mckinsey/...`のURLを%20エンコードで取れる)、BCG英1+和1、PwC Japan調査1、World Bank 8本(OKR API+curl。Pythonは社内プロキシ証明書で失敗→curl経由)。経産省の他社(BCG/デロイト/PwC/アクセンチュア/NRI/MRI/EY/KPMG/電通/ADK 約58本)は、202制限が出たので停止→900秒後に25秒間隔で再開(`consult_jp2.log`)。取得済みはスキップ・202/403/429で自動停止。
- 行き止まり: Effie(米)は404/有料、Effie豪州は事例のWebページのみ(全文は問合せ)。PwC Japan一覧はJS描画でリンク取れず。ピッチデッキは集約サイト頼みで権利が不明のため未取得(要判断)。

## 2026-11-11 ピッチデッキ(ユーザー許可「社内研究用に取って良い」)
- 取得16本→`~/ProposalCorpus/raw/pitch_decks/`(Airbnb2008/Tinder/YouTube(Sequoia memo)/LinkedIn/Square/Coinbase/Mixpanel/Intercom/Mint/Foursquare/AppNexus/Mattermark/Front/Buffer/Moz/MySQL)。経路: 9226ブラウザでSlideShareページ取得→スライド画像(webp 2048px)をcurl→JPEG→PDF化(`scratchpad/scripts/ss2pdf.py`)。全ページ画像のため文字抽出にはOCR/画像モデルが必要。WeWork他5本は削除済み(410)。
- 権利: 社内研究用のみ。再配布・転載しない。

## 2026-11-11 午後 URL一覧と会社MacでのPDF分析可否 Status: in_progress(収集はユーザー手動DLへ)
- ユーザー: 経産省PDFは自分でもDLできるのでURL一覧を出して/会社MacでPDF分析できるか確認。
- 出力: `提案書の型ライブラリ/経産省_コンサル広告会社受託報告書_URL一覧_20261111.csv`(561件、受託者・年度・URL・粗いタイトル・取得状況・優先)。経産省自動取得は停止(meti_loop.sh/cdpfetch停止)。取得済み8本は `~/ProposalCorpus/raw/consult_jp/`。
- 会社Macで分析可: PyMuPDF 1.28.2+Pillow(`~/.venvs/docwork`)、numpy(system python)、Swift+macOS Vision OCR(日英、bbox付き、約3秒/頁、`~/ProposalCorpus/tools/ocr`、`ocr.swift`)。tesseract/ocrmypdf/Ollama(192.168.0.11)は不可。画像のLLM分類は会社Macだと不可(個人Mac要)。pip downloadはプロキシ越しに可。
- ツール置き場: `~/ProposalCorpus/tools/`(ocr, ocr.swift, cdpfetch.mjs, ss2pdf.py)。

## 2026-11-11 夕 会社Mac分析開始 + 重要訂正 Status: in_progress
- **訂正**: METIの「202」は混雑制限ではなく**存在しないURL**の応答(存在しない999999.pdfも202、取得済み000810/050560は同条件で200)。URL一覧561件のうち未取得分は多くが公開停止/番号違いの可能性大。ユーザーも「全部ファイルなし」と報告。→ 一覧の再検証(存在確認)が必要。以前の「202=throttle」判断と900秒待機は不要だった。
- 分析ツール: `~/ProposalCorpus/tools/analyze_pages.py`(文字数・見出し文体・余白・色→`analysis/page_stats.csv`、`summary_by_group.csv`、`summary_by_doc.csv`)、`ocr_pages.py`(画像ページのVision OCR→`analysis/ocr_pages.jsonl`、再開可)。venv=~/.venvs/docwork(numpyなし、Pillowのみ)。長い報告書は先頭80頁のみ。
- 初期結果: 見出しは全グループで名詞句が95%超(文型見出しはPwC日本の一部のみ)。文字数中央値 Bain455/経産省745/MLIT1096/MGI2395/WB3471。

## 2026-11-11 夜 URL存在確認の結果と再訂正 Status: in_progress
- HEAD確認561件: 200=35(未取得27)、202=524、ERR=2(000242,000303)。結果=`~/ProposalCorpus/analysis/url_check.csv`、一覧別名版=`提案書の型ライブラリ/経産省_..._URL一覧_20261111_01.csv`(存在確認列付き)。
- **202の意味は未確定**: 999999.pdf(実在しない)も202だが、050745.pdfはHEADで200(18.5MB)なのにGETでは202(2回)。取得済みファイルのGETは200。「存在しない」とも「制限」とも断定できない。前の「202=存在しない」記述は暫定。
- 次: ユーザーに050745.pdfをブラウザで開けるか確認してもらう(開ければ202=GET側の配信待ち/ボット判定、開けなければ公開停止寄り)。取得27件(`analysis/fetch_todo.txt`)は未取得。Windowsのvision分類(task-proposal-lib-vision-01)の成果物はまだ未同期。

## 2026-11-11 夜 Windows vision分類の回収 Status: in_progress
- Windows(qwen3.8:27b vision、ローカルのみ)完了: 450頁分類(449成功)・見出し300件採点+書き換え案100件。成果物=`提案書の型ライブラリ/win_input_20261111/{page_labels,headline_labels}.{csv,jsonl}`。windows_inbox.mdに競合コピーが出たので本体へマージ済み(控え=scratchpad)。Windows側は同期先パスが指示書と違っていた(`Work/AI企画書審査エージェント開発/...`)。
- 結果: ピッチデッキ387頁=文章34%/図解27%/グラフ10%、見出しは名詞句56%・ラベル22%・結論文12%、品質1が55%。テキストPDF見出し300件の結論文率=Bain47%/MGI44%/WB29%/経産省17%/MLIT7%。
- 注意: 私のルール判定(英語見出しは名詞句99%)はLLM判定(Bain結論文47%)と大きく違い、ルール判定は不適。書き換え案は粗い(数字のみの見出しから捏造、「図26は…を示している」型)ので採用前に要確認。msg_qualityは甘めでばらつき。
- 次: LLM判定ベースで型ライブラリv2に反映、経産省URLの手動DL(050745の可否確認待ち)。

## 2026-11-11 夜 202の再訂正・手動DL取込・方針整理 Status: in_progress
- **202は「存在しない」ではなく不安定な応答**(050745/000570はHEAD202→後でGET200、HEAD200の27件でも自動GETは約25%しか成功)。自動取得は先方負荷を考え停止。ユーザーが手動DLした19件(マッキンゼー5/デロイト1/三菱総研4/野村総研9)を `~/ProposalCorpus/raw/consult_jp/` へ取込(計36本)。202の残り約524件は存在未確定=優先受託者からユーザーのブラウザで試す。
- 再集計: `analysis/page_stats.csv`(3,818頁)。OCRは未処理741頁のうち新規291頁を実行中(`ocr_pages.py`は再開可、ログ=analysis/ocr2.log)。
- Windows vision結果は前節。ユーザー方針(夕方): **報告書は提案書ではないので別メソッドで考える**。→ 報告書(経産省/MGI/WB/Bain)は「見出し・図表・文字量のベンチマーク」層、提案書(ピッチデッキ・MLIT企画書例・電通実案件)は「説得構造」層として分けて分析する。
- 次: 提案書らしい資料の収集(ピッチデッキ以外。電通/博報堂の企画書、自治体の公募型プロポ、コンペ提案書の公開例)、型ライブラリv2は2層構成にする。

## 2026-11-11 夜(clear後) OCR完了・集計更新・提案書収集の一次調査 Status: in_progress
- OCR(ocr2.log)=FINISHED。ocr_pages.jsonl 741頁。新規 `~/ProposalCorpus/tools/merge_ocr.py` で画像ページの文字数・見出しをOCRで補完→`analysis/page_stats_ocr.csv`、`summary_by_group_ocr.csv`(画像のみ頁は全群2%以下に)。文字数中央値: ピッチデッキ318/経産省等648/Bain447/MLIT1096/MGI2309/WB3439。見出し長: ピッチ20/経産省44/Bain53/MLIT86/MGI120/WB100。
- 提案書の一次調査(WebSearch): 自治体・電通/博報堂とも公開されるのは**選定結果・評価点・審査議事要旨・提案書作成要領**まで。落札者の提案書全文PDFは見つからず(情報公開請求/公開意向申出書が要る)。電通受注例(大阪市夢洲/長崎県PRC/横浜市園芸博/函館/2027園芸博協会 電通1284点vs博報堂1192点)と中国四国博報堂の広島県案件が、請求対象の候補。
- 次: (1)請求先候補を絞る、(2)審査講評(議事要旨)を「評価される提案の言葉」層として収集、(3)作成要領(枚数・配点)を制約層として収集、(4)電通社内の実案件はユーザー提供ベース。

## 2026-11-11 夜 審査講評・作成要領の収集(1〜2) Status: in_progress
- 経路: 自治体サイトへ会社Macのcurlは直接届かない(タイムアウト)→9226ブラウザ経由(cdpfetch.mjs、同一オリジンfetch)。ログ=analysis/eval_fetch.log、スクリプト=scratchpad/ev.sh。
- 取得8本→`~/ProposalCorpus/raw/proposal_eval/{hiroshima,osaka,osakacity,ryoma,sapporo}/`。講評つき議事要旨: 広島県 国勢調査広報(中国四国博報堂が2位)、ヤングケアラー啓発、サミット県産品(配点表あり、博報堂350/中国新聞338/HTV322)、大阪府 海外向け魅力発信(博報堂プロダクツJV 77.3点)。制約層: 坂本龍馬記念館 作成要領(24枚・10.5pt以上)、札幌 提案説明書、大阪市夢洲 選定結果(配点A体制5+5/B計画10/C技術提案…)。
- 404/失敗8件(広島3・長崎・横浜市・EXPO2027・大阪市1・函館・大津): WebSearchが返したURLは要約・変形されていて不正確。次はリンク元ページから正しいURLを辿る。
- 講評の型(暫定): 負の講評=「実現可能性が疑問」「指標構造/行動変容への道筋が不明瞭」「訴求力が未知数」「独自性が弱い」。正の講評=「課題を理解・整理」「ターゲットごとに目的とメッセージ」「独自アンケートで裏付け」「目標数値に具体性」。
- 次: 講評つき議事要旨を各県・市の「選定結果」ページから数十件に拡大、講評をLLM(Windows)で評価軸ごとにタグ付け。

## 2026-11-11 夜 講評収集の拡大+個人Macへ依頼 Status: in_progress
- 追加取得(9226ブラウザ経由、ev2.sh): 広島県6・大阪府3・高知県2・山梨県2・愛西市1・川崎市2(html)=合計23文書。残りURLは404(WebSearchが返すURLは不正確なことがある)。原文→`~/ProposalCorpus/raw/proposal_eval/`、テキスト化→Dropbox `提案書の型ライブラリ/eval_input_20261111/eval_docs.jsonl`。
- relay: personal_mac_inbox.md に task-031(Windows Ollamaでの講評タグ付け、出力 eval_tagged_20261111.jsonl / eval_axis_summary_20261111.csv)。ユーザー許可後に個人Macで実行。
- 次: task-031の結果回収→型ライブラリv2(報告書ベンチマーク層+提案書説得構造層)に反映。さらに講評収集を増やすなら高知県・広島県の他年度、枚方市等の正URLを辿る。

## 2026-11-11 夜 task-031 実行(個人Mac) Status: done
- Windows停止中だったので win_power.sh wake で起動→Ollama(qwen3.8:27b)で23文書をタグ付け。eval_docs.jsonl はDropboxオンライン専用(0B)だったので open -g でDL。スクリプト=scratchpad/tag.py(2並列、format=json、quoteは空白除去して原文部分一致を検証)。
- 結果: 講評あり14/skip 9/エラー0、146件(破棄1)。出力=`提案書の型ライブラリ/eval_tagged_20261111.jsonl`、`eval_axis_summary_20261111.csv`。
- 傾向(件数): 正=コンセプト・メッセージ15/独自性13/全体バランス12/ターゲット10/課題理解10。負=実現可能性13/ターゲット設定11/効果測定・KPI11。
- skipは川崎(2)・山梨(2、議事録は講評なし)・大阪市選定結果・龍馬・札幌・広島サミット(点数表のみ)。LLM分類なので軸の精度は未検証(quoteは原文一致のみ保証)。Windowsはshutdown 60秒予約を試みたがOllama使用直後で拒否→要shutdown-now。

## 2026-11-11 夜 task-031回収(講評タグ付け) Status: in_progress
- 個人Mac完了(qwen3.8:27b・Windows Ollama): 23文書→講評あり14/skip9、タグ付け146件(最優秀82/他58/次点6)。出力は指示の「同フォルダ」の解釈で**親フォルダ**=`提案書の型ライブラリ/eval_tagged_20261111.jsonl`・`eval_axis_summary_20261111.csv`(eval_input_…の中ではない)。
- 集計: 最優秀に付く+評価=コンセプト・メッセージ10/独自性10/ターゲット9。最優秀でない案への-評価=効果測定・KPI10/実現可能性9/ターゲット7。→「落とされる理由」はKPIの道筋・実現可能性・ターゲットの具体性。
- 注意: n=146・14文書・LLMタグ(目視検証未)・自治体の広報系に偏る。量的結論は暫定。

## 2026-11-11 夜 型ライブラリv2作成 Status: in_progress(v2初版done)
- 作成: `提案書の型ライブラリ/提案書の型ライブラリ_v2_20261111.md`(A層ベンチマーク=報告書の見出し・文字量、B層説得構造=講評146件の評価軸+配点+ピッチデッキの役割構成+B-4チェックリスト)。v1は残す。
- 主要結論: 落ちる提案はKPI・効果測定の道筋と実現可能性の具体性不足。勝つ案は課題理解→ターゲット別メッセージ→数値の根拠。広島サミット案件は「目標数値の具体性」が最大配点75点。
- 限界: n=14文書/146件・LLMタグ目視未検証・自治体広報に偏り。ピッチデッキ分類の文書数(36)は内訳未確認(16本+他の可能性)。
- 次: 講評をn≥50文書へ拡大、目視検証30件、電通実案件での検証、B-4をSkill化。

## 2026-11-11 夜 方針転換: 評価は停止、マッキンゼー流+デザイン統合→ChatGBC Skill Status: in_progress
- ユーザー指示: 自治体講評は政府系で通常クライアント案件に使える範囲が限定的→**評価の分析は停止**。重要=マッキンゼーの提案書の作り方のコツ+デザイン手法を、ChatGBC SharePointサイト刷新/AI活用第2回調査計画書で溜まったデザインスキルと統合し、最終的に**ChatGBCのSkillに反映**。
- 作成: `提案書の型ライブラリ/提案書の作り方_マッキンゼー流×デザイン統合_v3_20261111.md`(ロジックL1-10・ページの型・配色/文字/レイアウト・当方ルールとの衝突解決表・反映方針)、`ChatGBC用_提案書づくりモジュール_案_20261111.md`(約2,000字、Skill用)。
- 実測・観察: マッキンゼー日本語版=紺(#001f5f/#00587a)+シアン(#0096d0)+グレー、MS Pゴシック本文14-16pt/注記8-12pt、タイトルは結論文2行、表の右端に「日本への意味合い」列、❶❷❸、矢羽根ヘッダー、出典左下、強調1本のグラフ。手持ちマッキンゼー資料はローカルに経産省5本+MGI4本のみ(取得資料リストの13本のうち8本は未保管)。
- 統合の結論: 構造(結論文・示唆欄・❶❷❸・出典)はマッキンゼー、文字サイズ/色の役割/電通テンプレは当方ルール優先。
- ChatGBC反映: SKILL.mdを長くすると品質低下の実績(10/19)→まずナレッジ添付で試す。pushは chatgpt_skill.js(compare→push、1回でversion+2)、本人確認後。
- 次: 本人確認→部品化(矢羽根・示唆欄・❶❷❸・強調グラフをpython-pptxで電通テンプレ上に)→サンプル提案書1本→ChatGBC前後比較。

## 2026-11-11 夜 v3を開く依頼 Status: in_progress
- ユーザー依頼: v3.mdを開く(`open`で実行)。**ファイル名を答えるときはクリックで開けるMarkdownリンクにする**(feedback、要memory化)。コンテキスト約148k→/clear推奨。再開=「提案書の型ライブラリの続き。work_status/proposal_type_library_20261110 の最後の節を読んで」。次はpptx部品化(矢羽根・示唆欄・❶❷❸・強調グラフ)→サンプル1本→ChatGBC前後比較。

## 2026-11-13 pptx部品化+サンプル作成+ChatGBC反映方式の整理 Status: in_progress(本人確認待ち)
- 方式の結論: ChatGPT版でPPTXに出す都合上、**部品=Pythonファイル(dentsu_parts.py)をSkill最上位にテンプレpptxと並べて同梱**+**手順と規則=references/proposal-craft.md(新規)**+SKILL.md節10に3〜5行の案内、の3点セット。長文のSKILL.md追記はしない(10/19の品質低下の実績)。
- 作成(提案書の型ライブラリ/): `dentsu_parts.py`(矢羽根・番号丸・示唆欄・強調1本グラフ・数字カード・示唆列つき比較表・事例個票・施策→指標→目標・出典・finalize=未使用レイアウトとセクション削除)、`サンプル提案書_型ライブラリ部品_20261113.pptx`(7枚、数値は架空、9.4MB→1.4MB、sectionLst 0、重複パーツなし)、`proposal-craft_Skill用reference案_20261113.md`(約4,300字、構成+文字階層+色の役割+部品一覧+チェック)。
- 確認の限界: 会社Macのsoffice(~/.local/bin)はシステムフォントが見えず日本語が描画されない→図形配置のみ確認、日本語の折返しは本人が開いて目視(openで開いた)。ChatGPT側で `import dentsu_parts` ができるパスが通るかは未検証(要実機テスト。だめなら本文をコードブロックで読ませる)。Skill保存で safety_check が blocked になる既知挙動、.py追加で追加警告が出るかは未確認。
- 注意: 部品内に❶❷❸の文字は使わず丸図形+数字(Verdanaに❹が無く白丸になった)。LibreOfficeでFONT差替えはenv DENTSU_FONT。
- 次: ①本人がサンプルを目視→修正 ②push前にバックアップ+ChatGPTで import 可否テスト ③Skill反映(compare→push、本人確認後) ④同じ依頼を反映前後で比較。

## 2026-11-13 ChatGBC(ChatGPT Skill)へ反映 Status: done(実機の動作テストは未)
- ユーザー「サンプル良好、反映して」→ 9226で反映。バックアップ=GBC-Knowledge/output/skill_backup_20261113_craft(v253)。作業=output/skill_20261113_craft(proposal-craft.md / dentsu_parts.py / SKILL_20261113.md)。
- 内容: Skill最上位に `proposal-craft.md`(約4,300字)と `dentsu_parts.py`(15.6KB)を新規追加。SKILL.md節10に「Proposal / deck craft」段落(読む順・import方法・exec代替・手描き禁止)を1段落追加。push後 version 254、2ファイル+指示文とも一致、アイコン13115維持、safety_check=blocked(既知・要本人承認、使用は可能)。
- ツール: chatgpt_skill.js の対象を `.md` のみ→`.md/.py`に拡張(元=chatgpt_skill.js.bak_20261113)。
- 未了: ①ChatGPTで実際に `import dentsu_parts` が通るか(だめなら exec 方式の文言を強化) ②反映前後の前後比較(同じ依頼で、結論文タイトル・示唆欄・出典・文字サイズ) ③safety承認(本人)。
- 再開: 「提案書の型ライブラリの続き。work_status/proposal_type_library_20261110 の最後の節を読んで。ChatGBCの実機テスト(import可否と前後比較)から」

## 2026-11-13 ChatGBC実機テスト(import可否) Status: in_progress(前後比較が未)
- 9226・cg_run.jsで新規チャット(url=https://chatgpt.com/c/6af668c4-8ab0-8338-b3b9-b4e219379b9b、結果=scratchpad/ct/c1_*)。「ChatGBC Skillで Phoenix Zero SNS提案書3枚」を依頼。
- 結果: **import成功**。使用部品=content_slide/numbered_points/kpi_path/chevron_flow/insight_box/source_note/finalize、proposal-craft.md確認済み、レイアウト検証合格、PPTX生成。スライド1は結論文タイトル+❶❷❸丸+示唆欄+出典あり(画面確認)。exec代替は不要。
- 未: ①生成PPTXのDL・目視(文字サイズ/はみ出し) ②Skillなし(または旧版)との前後比較 ③safety承認(本人)。

## 2026-11-13 ユーザー確認・更新OK Status: in_progress(SharePoint更新履歴が未)
- ユーザー: 生成PPTXを目視して良好→前後比較は不要。safety承認の表示はユーザー側に出ていない(承認不要扱い)。反映作業は完了。
- 注意(ユーザー指示): 別チャットでアレココのコンテンツ読み込み(ChatGBC Skill/ナレッジ更新を含む可能性)が進行中。**Skillの再pushをしない。**今回のv254(proposal-craft.md/dentsu_parts.py/SKILL節10)が古い版で上書きされないよう、アレココ側は push前に compare で最新(v254)を取り込むこと。
- SharePoint ChatGBCページ(sites/GBCarekoko、page id 65)の更新履歴に「2026/11/13 提案書づくりの型を追加」を追記しようとしたが savepage が409(サイトメンバーが編集セッション中)。チェックアウトはされていない。強制せず保留。追記は scratchpad/ct/addrow.js(取得→行挿入→保存、既に11/13があればskip)。ユーザーが編集画面を閉じたら再実行。

## 2026-11-13 SharePoint更新履歴・画像消失 Status: in_progress(保存が409のまま)
- ユーザーが編集画面で保存した版(11/13 01:55)では、テキスト部品内のリンク付き<img>4枚(card_gpt/card_dify/steps_gpt/steps_dify、control id 54ab31/c7df39/940027/e811ae)が空になっていた(SharePointのRTEが除去)。heroとexamples(Imageウェブパーツ)は残存。
- 復元版=scratchpad/ct/fixed.json(4部品を11/11版のinnerHTMLに戻し+11/13行追加)。保存=`node scratchpad/ct/save.js fixed.json`(9226、savepage)。何度試しても409(サイトメンバーが編集セッション中)。9226に編集タブは無い→ユーザー側ブラウザの編集セッションが残っている可能性。
- 恒久対策案: リンク付き画像4枚はテキスト部品でなく、Imageウェブパーツ化(リンク設定つき)にすると編集画面で消えない。要ユーザー確認。
