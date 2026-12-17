---
name: pdf_translation_tool_project
description: 局員向けPDF（スライド）翻訳ツール計画。Dify翻訳＋ブラウザ側でPDF差し替え、見た目保持。中→日試作（Braised Beef Noodles）
metadata:
  type: project
---

**目的**: Claude Code/VS Codeを持たない局員が、ブラウザだけでスライドPDFを中↔日↔英翻訳し、見た目を保ったPDFで受け取る。ChatGPTは文字化け、PDF→PPTX変換は避けたい。

**合意した設計（2026-11-11）**: Dify（翻訳のみ、APIは局員ブラウザから呼べる）＋ SharePointに置く1枚HTML（pdf.js/pdf-lib、Noto Sans JP同梱）でPDF内の文字を位置付きで差し替え。

**作業フォルダ**: `Work/GBC_戦略企画部/GBC_ツール開発/PDF翻訳ツール/`（01_試作_Python / 02_ブラウザ版 / 03_Dify設定 / README.md）

**試作結果**（01_試作_Python）:
- 対象は簡体字・テキスト埋め込みの16:9スライド（24p/57p）。OCR不要。
- PyMuPDFで「行」単位に抽出（ブロック単位は離れた文字が混ざるので不可）。数字・英字のみの文字は触らない。
- 元文字を redact（fill=False、画像・図形は残す）→ 日本語を同位置に挿入。グラフ・写真・背景は保持できた。
- **文字化けの原因**: CFF形式のOTF（NotoSansJP .otf）を埋め込むと化ける。**TTF（可変TTFをfontTools instancerで静的化）なら正常**。ブラウザ版でもTTFを使う。
- 日本語は中国語より長い。1行は中央基準で幅を最大約1.2倍まで広げ、足りなければ縮小（下限45%）。折り返し段落はtextboxで縮小。

**未解決/次**: Difyの翻訳プロンプトに「文字数上限（元の字数×約1.3）」を渡す。2行以上の短ラベルの溢れ、小フォント化の抑制、全ページ実行、ブラウザ版(JS)への移植、Difyワークフロー作成、局員向け手順書。

**Why**: 局員がローカル環境なしで使える必要があるため。 **How to apply**: 続きは試作スクリプトを土台に、JS移植とDify連携へ進める。会社Macのpipは `https_proxy=http://proxy1.dentsu.co.jp:8080` 必須（[[feedback_d14461_pip_needs_corporate_proxy]]）。

**2026-11-12 進捗**: ブラウザ版v0.1完成（`02_ブラウザ版/dist/PDF翻訳ツール_v0.1_20261112.html`、10.6MB単一ファイル、mupdf.js WASM+Noto Sans JP subset TTF同梱、file://で動作確認済）。ヘッドレスChrome(puppeteer-core)でE2E確認（ダミー翻訳・手動貼り付け）。Difyは未接続（URL/APIキー未入手、`03_Dify設定/Dify設定手順.md`で作成）。
- 落とし穴: mupdf WASMのバッファ(asUint8Array)は必ず.slice()でコピー。wasmは `globalThis.$libmupdf_wasm_Module={wasmBinary,locateFile}` で渡す（blob importでURL構築エラー回避）。簡体字は Noto Sans JP に無く豆腐になる→警告。SharePointはhtml非表示→DLして開く。mupdf.jsはAGPL。
- 会社Macのproxy1は在宅等で名前解決不可の日あり→その日はプロキシ設定なしで通る。

**2026-11-12 Dify構築完了**: console.dj-dify.dentsu.jp（会社Mac=共有ブラウザ9226、ログイン済）に、DSLインポート(POST /console/api/apps/imports の yaml-content)→publish→api-keys発行をAPIで実施。アプリ「PDF翻訳エンジン」app_id=3c5b73ee-13f8-446f-915b-4d6bad773877、API=https://api.dj-dify.dentsu.jp/v1、モデルvertex_ai claude-sonnet-4-6。CORSは Origin:null 許可でfile://のHTMLから呼べる。実機E2E(ブラウザ版→Dify)でp1-3を19秒で処理しレイアウト保持OK。v0.2配布。DSLはJSON形式でもDifyが受理する。
**残課題**: APIキーを局員にどう配るか(共有キー埋め込み or 各自設定)の判断待ち / 2行以上の短ラベルが下で切れる(縮小下限調整) / 24p・57p全ページ品質確認 / 局員向け1枚手順 / 流行語など訳の質調整(用語集)。

**2026-11-12 キー配布方針決定**: 共有キーをHTMLに埋め込む（v0.3）。理由=社内にHTMLを置けるWeb置き場がなく、SharePointはHTML非表示のためURL配布不可（ChatGPCはサーバー側でキー保持＋ログイン）。キーはsrcに保存せず `DIFY_KEY=… node build.mjs` でビルド時注入。局員には社内限定で配布。未了=Difyアプリ側のレート制限/利用上限の設定。

**2026-11-12 v0.4**: 複数ファイル（順次処理・個別DL・ZIP一括）と元言語の自動判別（かな比率→日本語、漢字比率→中国語、他→英語）。同一言語なら別言語へ自動切替。ページ指定/用語集は全ファイル共通、手動モードは1ファイルのみ。

**2026-11-12 v0.5 多言語**: 12言語(ja,en,zh,zht,ko,th,vi,id,fr,es,de,ru)。langs.js(言語定義・判別・文字数見積)＋core.jsでフォント切替(主フォント＋日本語フォールバック)。フォントは google/fonts の可変TTFを fontTools で静的化→subset(tools/make_fonts.py)。落とし穴: 英字言語判定は1文字語(Y26のY等)を除外しないとスペイン語誤判定。一部のみ翻訳したPDFを再投入すると原語が混在して判別がずれる(テストは該当ページだけ切り出す)。未対応: アラビア語/ヒンディー語。

**2026-11-13 v0.6 PPTX対応**: src/pptx.js（正規表現でa:p段落を差し替え、fflateでzip）。グラフはc:strCache、SmartArtはdiagrams/data+drawing。autofitはp:txBody/dsp:txBody のbodyPrにnormAutofit。画像内文字は未対応(提案: Dify視覚モデル+塗りつぶし重ね、またはOCR)。scratchpadは日付が変わると消えるので、ビルド環境(npm i mupdf esbuild fflate)は都度再作成。

**2026-11-13 v0.7 画像内文字(方針A=Dify視覚モデル+塗りつぶし重ね)**: PDFのみ対応。配布物 `dist/PDF翻訳ツール_v0.7_20261113.html`。新Difyアプリ「PDF画像翻訳エンジン」app_id=0e59f7c5-537c-4878-9a12-59955e0367f8（console API: imports→workflows/publish→api-keys、CSRFは cookie `__Host-csrf_token` をX-CSRF-Tokenへ。既存アプリの上書きは imports に app_id 指定）。画像用APIキーは別（text用と別、DIFY_IMG_KEY でビルド時注入。キー値は scratchpad のみ、Dropbox非保存）。
- **落とし穴**: Claude視覚モデルに「bbox座標」を答えさせると大きくずれる（正規化1000・ピクセル・グリッド重ねすべて不可）。→ 画素処理(src/imgtext.js: 勾配→横橋渡し→連結成分→行マージ)で文字行を検出し、番号つき赤枠画像を送って**番号で答えさせる**方式にした。番号札は枠の左外側に置く（上に置くと隣の行と取り違える）。
- 影用の黒い画像(mean<8)は除外。後から描かれる画像と重なる文字は触らない（塗りつぶしが上の画像を潰すため）。訳が原文と同じ(ID等)・絵文字は除く。背景が単色(最頻色50%以上)でなければ未翻訳。このモデルは temperature 指定不可(Messages.create error)。
- 検証: 57p版のp25/p10等で実Dify E2E OK（文字行検出~20ms/画像、Dify 7秒/画像、並列3）。p17などベクタ文字側の重なり/縮小は従来どおり品質課題（全ページ品質確認で扱う）。
- **残**: PPTXの画像内文字、Dify利用上限(管理者設定)、全ページ品質確認(特に長文の重なり・簡体字残り)、局員向け1枚手順、海外拠点疎通テスト。

**2026-11-13 v0.8 Word/Excel対応**: 配布物 `dist/資料翻訳ツール_v0.8.html`（名称を「資料翻訳ツール」に変更、キー埋め込み=局員のAPIキー入力は不要。キーは旧v0.7のHTML内`a-key`/`a-imgkey`から取り出してビルド時注入できる）。src/office.js新設(docx=w:p段落、タブ区切りで断片化、最長runに訳文を入れ他のw:tを空に／xlsx=sharedStrings+inlineStr+メモ+図形a:p)。落とし穴: openpyxlはinlineStrを`&#20135;`の数値文字参照で書く→unescで数値参照対応が必要(pptx.js修正済)。シート名・数式内文字列は翻訳しない。実Dify E2E(中→日・中→英)とPDF/PPTX回帰OK。**残**: Dify利用上限、全ページ品質確認(p17)、局員向け1枚手順、海外疎通テスト、PPTX/Word/Excelの画像内文字、Word/Excelの実ファイルでの確認(局員の実物)。

**2026-11-13 方針追記**: ①配布HTMLの名前は日付なしのバージョン管理 `資料翻訳ツール_v0.8.html`（v0.9…と上げる。出力ファイルの日付は従来どおり）。②画面上部に「自己責任・GBC側は責任を負わない・AI(Claude)に送信される」注意書きを常設（template.html）。③会社ルール: ClaudeやOpenAI系なら安全扱い。現在のDifyモデルはVertex AI経由のClaude(=Anthropicモデル)。

## 公開URL(ChatGPT Sites, 2026-12-02時点)
- GBC２版(ワークスペース『Dentsu Inc. GBC２』, 本人がChromeで作成・v0.9): https://document-translation-tool.dentsu-inc-g-6157.chatgpt.site
- 全社版(電通ワークスペース, 11/21公開, v0.8+注意書き): https://shiryohonyaku-tool.workspace-255367.chatgpt.site
- どちらもDifyキー埋め込みHTML。社外・第三者転送禁止。
