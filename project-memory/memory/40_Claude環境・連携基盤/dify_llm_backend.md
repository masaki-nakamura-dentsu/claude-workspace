---
name: dify_llm_backend
description: 会社Dify(汎用LLMアプリ)をOllama代わりの軽作業オフロード先として使う。アプリID・呼び出しCLI・キー置き場・注意点
metadata:
  type: reference
---

2026-11-22 構築。会社Dify(費用は会社負担、本人確認済み)にLLM専用ワークフロー「汎用LLM(Claude Haiku 4.5)」を作成・公開。Claude Code本体のトークンは減らない。減るのはスクリプトに振った作業分のみ。

- コンソール=https://console.dj-dify.dentsu.jp (app.dj-dify...はログイン不可、使わない)。API=https://api.dj-dify.dentsu.jp/v1/workflows/run。
- アプリID 5d5f21e0-4aa2-4eee-9a2e-3d2f81b74bcf。入力 system(任意)/prompt、出力 text。モデル=Vertex Claude haiku-4-5@20251001、同時実行12。
- キー: `~/.config/dify_llm/haiku.key`(Dropbox外、600)。呼び出し: `.claude-sync/Scripts/dify_llm/dify_llm.py "prompt" [-s system] [-f file]`(stdin可)。
- 使えるモデル(Vertex): Claude 4.5/4.6/Sonnet5、Gemini 2.5〜3.8、Mistral。Bedrock: Claude5・Qwen・DeepSeek等。Azure: gpt-5.x。別モデル版はアプリ複製+モデル変更で作る。
- 罠: Vertexプラグインは completion_params に temperature を入れるとエラー。DSLインポート(app_id指定で上書き)+publishでアプリ更新できる(console APIはX-CSRF-Token必須、9231のProfile 1)。
- 注意: Difyに入出力ログが残る。機密・個人情報は社内ルール確認後。関連 [[ollama_qwen_remote_backend]] [[browser_account_routing]]

**2026-11-22 追記(運用ルール・本人指示)**
- Sonnet版(App 8fd35c85-27f4-4b32-8118-a16246ba1fb2, vertex claude-sonnet-5, キー sonnet.key)とGemini版(App e93298b2-a599-4c22-8e35-e29b6a4a35ec, gemini-3.8-flash, キー gemini.key)を追加。`dify_llm.py -m haiku|sonnet|gemini`。疎通OK。
- **従来Ollamaに頼んでいた作業は全て会社Difyへ移行**(費用は会社負担)。[[ollama_qwen_remote_backend]]の「Ollamaに回す提案」は置換。
- **Claude Codeの5時間/週間使用量が90%超になったら、以降はDify Sonnet経由で作業**(本人指示)。使用量は私から自動では見えない(statuslineに出ていない)ため、本人申告か表示で把握。Why: 個人契約のトークン節約。
- 注意: アプリ更新のPUT /console/api/apps/{id}は name/description を必ず渡す(省略するとアプリ名が上書きされる)。

**2026-11-22 方針変更(本人指示・上の「90%超」ルールを拡張)**: テキスト入出力だけの作業(要約・分類・翻訳・下書き・採点など)は、使用量に関係なく**常に**会社Difyへ。90%超のときは、それ以外でも寄せられる作業をSonnet経由にする。Why: 個人契約のトークン節約、費用は会社負担。How: 既定=sonnet(質)、haiku(軽い大量)、gemini(長文・大量)。ツール操作が要る作業はClaude Code本体。

**2026-11-22 本人確認**: 会社契約のDifyなので、機密・個人情報を渡してもよい(渡す前の確認は不要)。上の「機密は確認」注意は廃止。ただしDify以外の外部サービス(Ollama以外の個人契約AI等)には従来ルールのまま。

**2026-11-26 画像対応(本人指示「画像対応して」)**
- 画像用アプリ「画像読み取りLLM(Claude Sonnet 5)」App 53cc473d-344a-4209-b67f-b5f75960a36a。キー `~/.config/dify_llm/vision.key`(会社Macのみ設置。他マシンはDifyでキー発行して置く)。
- 呼び方: `dify_llm.py -i 画像 [-i 画像…最大5枚] "指示"`。送る前にsipsで長辺2000pxのJPEGへ変換するためMac専用(Windowsは未対応)。
- **How to apply:** 画像の判別・読み取り・写真の一次評価は、自分でReadせず -i でDifyへ回す(トークン節約)。
- `-m`省略時の既定をhaiku→sonnetに修正(会社Macにhaiku.keyが無く失敗していた)。

**2026-11-26 本人指示(厳守)**: 「私に聞かなくても自動的にDify LLMを使い、個人のトークン消費を最大限下げる」。グローバルCLAUDE.mdのDifyルールを更新(画像も対象、素材は読まずに直接渡す)。個人Macのキー設置は `setup_vision_key.js`、personal_mac_inbox task-035。

**2026-11-26 画像直読み防止hook(本人指示)** 会社Macの `~/.claude/settings.json` PreToolUse(Read) → `.claude-sync/Scripts/hooks/block_image_read.py`。画像拡張子のReadを拒否して `dify_llm.py -i` へ誘導。例外は `touch ~/.claude/allow_image_read` 後の1回だけ(5分)。Mac以外・vision.key無しは素通し。settings.jsonは `.claude-sync/settings.json` へのリンクで両Mac共通(片方で変えれば両方に反映、個別登録は不要)。個人Macでも動作確認済み(task-036)。

**2026-11-26 画像生成の可否(確認のみ、生成は未テスト)** Vertexに `gemini-3.1-flash-image` / `-preview` が有効、ツールプラグイン `gemini_image` も導入・認証済み。生成用アプリと呼び出しCLIは未作成。

**2026-11-26 画像生成を構築(上の「未作成」は解消)** アプリ「画像生成(Gemini 3.1 Flash Image)」App 25b6f747-f436-4b9b-92f3-8b161ba14b31、キー `~/.config/dify_llm/image.key`(会社Macのみ)。呼び方: `.claude-sync/Scripts/dify_llm/dify_image.py [-a 16:9|1:1|9:16|4:3|3:4] [-i 参照画像…最大5] -o 出力.png "指示"`。生成・参照画像の編集とも疎通OK、16:9は1376x768。
- 解像度は1K固定。2Kは `PluginDaemonInnerError: bufio.Scanner: token too long` で失敗した(4Kは未試行だがより大きい)。
- 縦横比はworkflowのIF分岐でLLMノードを切替(completion_paramsは変数にできない)。
- 動画生成: 2026-11-26時点でこのDifyワークスペースのモデル・ツール一覧に動画生成(Veo等)は見当たらない。追加には管理者対応が要る見込み(未確認)。

**2026-11-26 本人指示** 画像の生成・編集は今後Dify経由が基本(グローバルCLAUDE.mdと skill image-gen-prompting / codex-direct / gemini-web-direct に反映)。例外: 本人指定、GlobalQ 4コマのGemなど既存の専用手順、1K超やDify失敗。動画生成は今回手を付けない(本人判断)。個人Macの image.key は personal_mac_inbox task-037(`setup_vision_key.js` は vision.key と image.key の両方を発行)。

2026-11-26 個人Macにも image.key を設置し、dify_image.py の生成・編集を確認済み(task-037 done)。

**2026-11-27 分散先の追加調査(本人依頼、未構築)**
- Gemini 3.x(Vertex)に `grounding`/`url_context`/`code_execution`、Azure gpt-5.4/5.6に `enable_web_search` のパラメータあり=追加キーなしでウェブリサーチ用アプリを作れる見込み(実行テストは未実施)。brave/tavily/perplexity/firecrawl/jinaプラグインは未認証(キー必要)。
- 他に whisper(文字起こし)、gpt-4o-mini-tts(読み上げ)も利用可能。
- 提案: ①ウェブリサーチ用アプリ+CLI ②資料・メール/Teamsを抽出してそのままDifyに渡すラッパー ③文字起こし。本人の回答待ち。

**2026-11-27 ウェブリサーチと抽出ラッパーを構築(上の「回答待ち」は解消)**
- アプリ「ウェブリサーチ(GPT-5.6 terra+Web検索)」22d428d9-5463-4fb2-8091-0e8a875720f9(web_gpt.key)、「ウェブリサーチ(Gemini 3.8 Flash+Google検索)」68afefdd-3329-4ef6-9e1d-390cde5b06a0(web_gemini.key)。会社Macに gemini.key も新規発行(未設置だった)。
- CLI: `dify_web.py`(既定gpt、-m gemini|both、-o)、`dify_ask.py`(pdf/pptx/xlsx/docx/--mail/--teams/--url、15万字超は分割)。
- 比較結果(各2問): GPTの決算数字は短信と一致。ただし通期オーガニック見通しの下方修正を落とした。Geminiは初回に2024年の決算を「直近」と回答(指示追加で解消)、ベトナム広告市場の質問で404の架空URLを8件出した。→既定GPT。dify_web.py は末尾にURL実在チェックを付ける。
- 会社Macの外部アクセスはPACのプロキシ経由(proxy1.dentsu.co.jp:8080)。素のcurlはタイムアウトする。dify_web.py がPACから自動取得。
- (2026-11-27の設置前の状態) 個人Macのキーは未設置(`setup_vision_key.js` で5種まとめて発行できるように更新済み)。
- 2026-11-27 個人Macにも web_gemini / web_gpt キーを設置済みで、dify_web.py / dify_ask.py が動くことを確認(appr-002)。
- 2026-11-27 画像生成アプリ(25b6f747…)をDifyの画面で開くとチェックリストにエラー(終了ノード6個の出力変数 text/files が重複、無効な変数)。下書きと公開版のノード・接続は同一で、API生成は正常(1:1で確認)。画面から再公開はできない状態だが利用に支障なし。今後このアプリを直すときは、変数集約などで終了ノードを1つにする必要がありそう(未検証)。


## 利用ルール(2026-11-30 グローバルCLAUDE.mdから移した原文。現行ルール)

- **会社Dify(費用は会社負担)を自動で最大限使い、本人のトークン消費を最小にする(本人指示、都度の確認は不要)**: 要約・分類・抽出・翻訳・下書き・書き換え・採点と、画像の判別・読み取り・写真の一次評価は、使用量に関係なくDifyへ。`.claude-sync/Scripts/dify_llm/dify_llm.py`(既定sonnet、軽い大量は`-m haiku`、長文・大量は`-m gemini`、画像は`-i 画像`を最大5枚)。Ollamaは使わない。
  - 素材を自分で読んでから渡さない。ファイル/抽出テキストは`-f`やパイプ、画像は`-i`で直接渡す(PDF・pptx・docx・メール/Teams履歴はスクリプトで文字抽出してそのまま渡す)。長い出力はファイルに書き、必要な部分だけ読む。件数が多いときはスクリプトで分割して回す。
  - Claude本体がやるのは、ファイル編集・コマンド実行・本人の文脈が要る判断・最終確認。縮小(長辺2000px)では足りない細部の画像確認だけは自分で見る。Difyの結果の数字・固有名詞は成果物に使う前に確かめる。
  - Difyが失敗した/このマシンにキーが無い場合は、一言伝えて自分で続ける。画像はMacのみ対応。Claude Codeの使用量が90%超なら、可能な作業をすべてDify Sonnetへ寄せる。機密・個人情報も会社契約のDifyに渡してよい(確認不要)。memory `dify_llm_backend`。
  - **中身を知りたいだけの資料・履歴・ページは`dify_ask.py`**(同フォルダ): `dify_ask.py "質問" 資料.pdf 表.xlsx` / `--mail 語…` / `--teams 語…` / `--days N` / `--url URL`。抽出からDifyまで1コマンドで、素材は自分のコンテキストに入れない。
  - **調べ物は`dify_web.py "質問"`が基本**(既定GPT。`-m both`で突き合わせ、長ければ`-o`)。WebSearchは裏取りや短い確認に使う。末尾の【リンク確認】で開けないURLは根拠にせず、成果物に載せる数字は原本で確かめる(GeminiはURLの捏造が出る)。
  - **画像の生成・編集も会社Difyが基本**: `.claude-sync/Scripts/dify_llm/dify_image.py [-a 16:9] [-i 参照画像] -o 出力.png "指示"`。Codex/Gemini Webを使うのは、本人が指定したとき、既存の専用手順(GlobalQ 4コマのGem等)、Difyで足りないとき(1K超の解像度・Difyの失敗)だけで、切り替えるときは一言伝える。動画生成はDifyでは不可。
