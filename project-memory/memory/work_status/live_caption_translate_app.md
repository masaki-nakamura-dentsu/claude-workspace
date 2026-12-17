# ライブ字幕翻訳アプリ(Swift, 個人Mac)

## 2026-12-05
Status: in progress
What: ~/Dropbox/中村正樹/ライブ字幕翻訳/ にSwiftアプリ作成(SpeechAnalyzer認識+Apple Translation、システム音声はScreenCaptureKit、字幕オーバーレイ)。区切り・二重取り(マイク/システム)対策まで実装。翻訳が遅いため、API案(OpenAI Realtime)は却下され、ChatGPT(会社, 9229 chatgpt-work-bot)のブラウザにテキストを流して訳をテキストで受ける方式に変更中。ログ ~/Library/Logs/LiveCaption.log。
Next: node橋渡し(CDP)+アプリに「翻訳エンジン:ChatGPT」追加。

## 2026-12-05 (続き)
Status: blocked(ユーザーのChatGPTログイン待ち)
What: chatgpt-work-bot(9229, プロファイル~/.chrome-profiles/chatgpt-work-bot)を起動したが未ログイン。ウィンドウを前面表示済み。chatgpt_bridge.js(node/CDP, 一時チャット, [EN]/[JA]で訳だけ返させる)とSwift側ChatGPTBridge+エンジン切替UIを実装、ビルドOK。DOMセレクタ(stop-button/assistant role)はログイン後に実機検証が必要。
Next: ログイン確認→bridge単体テスト(英文を流して日本語が返るか・所要時間)→アプリでエンジン「ChatGPT」を試す。

## 2026-12-05 (ChatGPT経路 動作確認)
Status: in progress
What: ChatGPTログイン済み。DOM変化に対応(composer=[contenteditable][role=textbox]、返信=[data-dil-response])。bridge単体テストOK(en→ja 初字1.9秒/完了2.9秒、ja→en同等)。アプリ再ビルドし engine=chatgpt で起動。専用ブラウザは画面外に戻した。実YouTubeでの体感・遅延は本人確認待ち。
Next: 本人の試用結果を受けて、送信タイミング(途中経過を送るか)調整。

## 2026-12-05 (ChatGPT音声会話モード方式)
Status: in progress(本人の試用待ち)
What: 文字送信方式は遅い→ChatGPT「音声会話」モードを使う方式に変更。chatgpt_voice_bridge.js: 専用ブラウザ(9229)に自分のタブを開き、init scriptで getUserMedia をアプリ音声(24kHz PCMをbase64でevaluate→MediaStreamDestination)に差し替え、ChatGPTの声は muted/音量0/AudioNode.connect無音化。先に文字で通訳指示→音声会話開始(通常チャット必須、一時チャットは音声ボタン無し)。訳文は DOM([data-chatgpt-assistant-response] [data-markdown-text-style=assistant-message])をポーリングし1文字ずつ流れる。原文は[data-user-message-bubble]。送信はEnterでなく「送信」ボタンclick。Swift側 VoiceBridge.swift+エンジン「ChatGPT(音声・低遅延)」(engine=voice)。単体テスト: 英語読み上げ→話し始め約6秒で訳が出始め以降ストリーム。ターン分割はサーバVAD任せで文途中で切れることあり(user↔assistantの対応もずれる)。
Next: 本人の実機体感→遅延・分割・ミュート(音が出ていないか)確認。必要なら指示文の調整(短く区切る等)。

## 2026-12-05 (区切り短縮)
Status: in progress
What: 音声会話の1ターンが長い問題→ページ内の音声流し込みで、話し続け約1.8秒以降の息継ぎ(最長4.5秒)に0.7秒の人工の無音を挿入して区切りを強制。溜まった遅れは無音を捨てて詰める。単体テストで1ターン数秒に短縮。
Next: 本人の体感確認(SPEECH_CUT/SPEECH_MAXで調整)。

## 2026-12-05 (表示・区切り2回目)
Status: in progress
What: ターン番号がDOMの古い会話消去でずれ字幕が上書きされる問題→メッセージ固有ID(data-chatgpt-search-unit-key)で管理。区切りを SPEECH_CUT1.2/MAX3.0/GAP0.6に短縮。字幕は3件表示・パネル高360・訳文は末尾84字だけ表示(3行超で見えなくなる対策)。マイクの声が🔊扱いになる点は未対応(音声を混ぜて流すため判別不可)。
Next: 本人の体感確認。

## 2026-12-05 (表示2行化・区切り3回目)
Status: in progress
What: 実YouTubeログで、連続発話時にChatGPTが複数ターンをまとめて1回で訳し長くなると判明。字幕は『2行に収まる末尾』を文の切れ目から表示(言語・フォントサイズ・画面幅から文字数計算、旧84字固定は英語で1行しか使えなかった)。SPEECH_CUT1.0/MAX2.4、指示文に『まとめず短く訳す』追加。
Next: 本人の体感確認。次回は work_status/live_caption_translate_app を読む。

## 2026-12-05 (強制区切り4回目・移動修正)
Status: in progress(本人の体感待ち)
What: 試用結果=普通に話すと1秒も息継ぎがなく区切られない。SPEECH_CUT0.5/MAX1.5/GAP0.6に変更(話し始め0.5秒以降の小さな息継ぎ、無ければ1.5秒で人工の間を入れる)。字幕移動が2回目以降できない件→isMovableByWindowBackground(透明部分で効かない)をやめ、自前ドラッグ(DragHostingView: mouseDown/Dragged→setFrameOrigin)に変更。移動オン中は全面に薄い背景+黄色点線枠で掴める範囲を表示。再ビルド・再起動済み。
Next: 体感確認。細切れすぎれば SPEECH_MAX を1.8〜2.0へ。

## 2026-12-05 (移動枠撤去・会議ログ検証)
Status: in progress
What: 移動オン時の薄い背景/黄色点線枠は邪魔との指摘で撤去(ほぼ透明0.004の背景だけ残し掴める範囲は維持)。実会議ログ(UTC01:00-01:17, 157ターン)検証: 翻訳自体は出ているが、(1)1ターンが300字超になる(ChatGPTが複数発話をまとめる/遅れを取り戻す)ため字幕は末尾2行だけで前半が見えない (2)原文(別認識)と訳のターン対応がずれる (3)同言語の復唱や短縮・欠落(例:turn4日本語を返す)。
Next: 本人の「ちゃんと翻訳されていない」の具体例を確認→まとめ訳対策(ターン短縮・3行表示)。

## 2026-12-05 (3行表示・区切り5回目)
Status: in progress(本人の体感待ち)
What: 字幕を3行表示(lineLimit3、末尾文字数cap=1行×2.8、パネル高480)。SPEECH_CUT0.4/MAX1.0/GAP0.6に短縮。再ビルド・再起動済み。
Next: 体感確認。細切れすぎればMAXを1.3へ。

## 2026-12-05 (表示遅延対策)
Status: in progress(本人の体感待ち)
What: 本人所見=ChatGPT画面では訳せているが字幕表示が遅れる。原因候補: 120msポーリング+毎回DOM全体のinnerText取得(会話が伸びるほど重くなる)。対策: ページ内MutationObserverで変化を即Node側へ通知(exposeFunction __lcPing)、snapshotは直近10メッセージだけ読む、最初のbase集計は1回だけ全件、完了判定1.5→1.2秒。node --check/ビルドOK、実機未検証。
Next: 体感確認。まだ遅ければ Swift側(Model.voiceTurn/Overlayのアニメ)と stdout 経路の時刻をログに入れて区間ごとに計測。

## 2026-12-05 (原文リアルタイム表示・行ごと強制分割・移動は箱だけ)
Status: in progress(本人の体感待ち)
What: (1)voiceモードでもアプリ側SFSpeech認識を併走し、認識中の日本語/英語原文を箱の上に小さく🎙でリアルタイム表示(model.liveOriginal、4秒で消える。ChatGPTのuser bubbleとの対応ずれ表示は廃止)。(2)ChatGPTが複数発話をまとめて長く訳す(ログで確認、音声側の区切りだけでは防げない)ため、表示側で訳文を「1行ぶん」(文末→読点→空白→強制)に分割し最新3行を1行1かたまりで表示(Overlay.chunks)。(3)移動: パネル全体ではなく灰色の字幕の箱の上にマウスがあるときだけクリックを受ける(60Hzタイマーで ignoresMouseEvents 切替、箱の座標はPreferenceKeyでOverlayController.boxへ)。透明部分はクリックが下のアプリへ通る。字幕が無いとき移動オンなら箱に「ドラッグして…」を出す。ビルド・再起動済み、実機未検証。
Next: 体感確認(原文表示の見え方、1行分割の読みやすさ、箱外クリックが通るか)。

## 2026-12-05 (アプリ側認識を撤去・ChatGPT画面の原文/訳文をそのまま表示・移動をタイマー直接駆動)
Status: in progress(本人の体感待ち)
What: 本人指摘=voiceモードのアプリ側音声認識は不要、ChatGPT画面の文字起こし(user bubble=原文/assistant=訳)をリアルタイム表示すればよい。(1)voiceでSFSpeech認識を完全撤去(音声は流すだけ、音声認識の許可も不要に)。(2)bridgeが最新user bubbleを話している最中から {live} で流し、字幕は直近2件を「🎙原文(小)+訳文(大・2行)」で表示、訳が始まる前は原文だけ先に出る。user bubbleが取れなかったターンはliveで補完。(3)移動が反応しない件→Viewのmouse eventに頼らず、60Hzタイマー内でマウス位置/ボタン状態から直接 setFrameOrigin(ログ "drag start")。移動トグルは起動ごとにオフ(非永続)。再ビルド・再起動済み、GUI実機未検証。
Next: 体感確認(原文が出るか・移動できるか)。ダメなら ~/Library/Logs/LiveCaption.log の "drag start" 有無で切り分け。

## 2026-12-05 (3件表示・移動の根本原因修正)
Status: in progress(本人の体感待ち)
What: 字幕を直近3件表示に。移動不可の原因=字幕の箱の座標を取るPreferenceKeyが更新されず box=0(ログで確認)→GeometryReaderのonAppear/onChange(size)で座標を直接保存に変更(box正常化を確認)。移動トグルは永続化し起動時にも反映(従来は起動時に未反映)。現在 movable=オン。
Next: 本人の移動確認。ダメなら log の "drag start"/"hit" を見る。

## 2026-12-05 (表示秒数の入力・履歴スクロール)
Status: in progress(本人の体感待ち)
What: (1)「字幕を表示しておく秒数」を数値入力に(既定9秒、UserDefaults holdSeconds、1以上)。字幕は消さずに履歴300件保持し、表示側で秒数フィルタ(model.visibleCaptions)。(2)字幕の箱の上でスクロール(ホイール/2本指)すると過去の字幕に戻れる(3件ずつ窓、黄色の「↑過去の字幕」表示、20秒操作なしで最新に戻る)。ホバー検知タイマーを常時稼働にし、移動はmovableオンのときだけ。箱の上ではクリックが下に通らない(箱の外は通る)。
Next: 体感確認。

## 2026-12-05 (履歴スクロールを滑らかに)
Status: in progress(本人の体感待ち)
What: 件数刻みの履歴を廃止→箱の上で上スクロールすると履歴ビュー(SwiftUI ScrollView、全履歴300件、高さ300、慣性つき)に入る。「最新へ」ボタン、最下部で5秒/20秒無操作で自動で最新に戻る。DragHostingView.scrollWheelは履歴表示中だけsuperへ流す。字幕が時間切れで消えている間は箱が無く履歴に入れない(要検討)。
Next: 体感確認。

## 2026-12-05 (消えた後も履歴スクロール)
Status: in progress(本人の体感待ち)
What: 字幕が時間切れで消えても、履歴(captions)があれば、直前の箱と同じ大きさ(lastH)の透明な箱(opacity0.004)を残し、その上で上スクロール→履歴ビューに入れる。透明箱の上はクリックが下に通らない。
Next: 体感確認。

## 2026-12-05 (枠の常時表示・履歴後に枠が大きいまま問題)
Status: in progress(本人の体感待ち)
What: 履歴を見て最新に戻ると枠が大きいまま→原因は枠の高さ(lastH)を履歴表示中の大きさで記録していたこと。記録をやめ、空き枠の高さは文字サイズから算出(fontSize*3.4+28)。字幕が無いときも、移動モードに関係なく常に半透明グレーの空枠(opacity0.45)を表示(字幕あり0.72)。空枠の上もクリックは下に通らない。
Next: 体感確認。ここで /clear を勧めた(次回は work_status/live_caption_translate_app を読む)。

## 2026-12-05 (空枠の高さを戻す)
Status: in progress(本人の体感待ち)
What: 字幕が無いときの灰色の空枠が縦に高すぎ→minHeightを fontSize*3.4+28 から fontSize*1.3+28(1行ぶん)に変更。Overlay.swift:213。再ビルド・再起動済み。
Next: 体感確認。足りなければ係数1.3を調整。

## 2026-12-05 (アイコン・名称AI字幕)
Status: in progress
What: アプリ名を「AI字幕」に変更(AI字幕.app、旧LiveCaption.appは削除、実行ファイル名はLiveCaptionのまま)。アイコンは案3(黒地の字幕バッジ「字」「Aa」+金色)、AppIcon.icnsをbuild.shで同梱。本人の見立て=ChatGPT対応言語なら日英以外も可。現状 chatgpt_voice_bridge.js の PRIME が日英固定、Apple翻訳/認識エンジンも en/ja のみ。多言語化には言語選択UI+PRIME差し替えが必要(未着手)。会社Macは macOS26以上・Swiftツールの有無が未確認。
Next: 多言語化の可否・会社Mac確認の指示を待つ。

## 2026-12-05 (多言語化・音声エンジン)
Status: in progress(本人の体感待ち)
What: 音声エンジン(voice)に「通訳する言語」言語A⇄言語B(既定 英語⇄日本語、UserDefaults langA/langB、候補メニュー29言語+自由入力)を追加。Swiftが指示文を組み立て環境変数LC_PRIMEでchatgpt_voice_bridge.jsへ渡す(未設定時は従来の日英文)。A/Bどちらでもない言語はBに訳す。変更で自動再接続。AppleエンジンとChatGPT(文字)は日英のまま。ビルド・再起動済み、実機未検証(例:中国語⇄日本語で確認が必要)。
Next: 実機で他言語を試す。右から左の言語(アラビア語等)の字幕の見え方は未確認。

## 2026-12-08 (task-046 配布版 作業中)
Status: in progress
What: 作業フォルダは Work/GBC_戦略企画部/GBC_ツール開発/20261208AI字幕アプリ開発/(旧GBCインテリジェンス/…から本人が移動。会社Macと共有)。src/ に配布版ソース。実装済み: Config(config.json+LC_*環境変数)、Environment(node/ブラウザ検出・ポート所有検査・専用ブラウザ起動・自己診断 --selfcheck・--bridgetest)、selectors.json外出し、playwright-core同梱(vendor)、権限案内、多重起動防止、バンドルID jp.local.aijimaku(ad-hoc署名)。ChatGPT(文字)エンジンは配布版から削除。ビルドOK、--selfcheck/ポート衝突NGは確認済み。
Next: bridgetest(別ポート9237+PATH最小)、/tmpコピー起動確認、zip化→.claude-sync/Scripts/ai_caption_dist/、README_会社Mac.md、Result記入、Teams [DONE]。

## 2026-12-08 (task-046 完了)
Status: done
What: 配布版ビルド・検証完了。zip/README/config/selectorsを .claude-sync/Scripts/ai_caption_dist/ に配置、作業フォルダ(GBC_ツール開発/20261208AI字幕アプリ開発)にもzip・README・src。inbox task-046 を done、appr-005を done/へ。Teams[DONE]送信。詳細(設定項目・検証・未検証)は inbox task-046 の Result。個人Mac用config=config.personal_mac.json(port9229)。個人Macで配布版を使うかは未確認(本人に要確認)。
Next: 会社Macで導入テスト→ChatGPT Enterprise画面のselectors調整。

## 2026-12-08 (会社Mac導入・診断)
Status: in progress(本人の許可・ログイン待ち)
What: 個人Macで配布版ビルド(task-046完了、置き場=.claude-sync/Scripts/ai_caption_dist/ と Work/GBC_戦略企画部/GBC_ツール開発/20261208AI字幕アプリ開発/)。会社Mac(d14461)の ~/Applications/AI字幕.app に導入(署名valid・arm64・最低26.0)。--selfcheck: macOS26.6.2/node/Chrome/プロファイル/ポート9235 OK、画面収録=未許可(NG)、マイクOK(親プロセス継承の可能性)、ChatGPTログイン・Apple翻訳は未確認(voiceでは不要)。
Next: 本人が起動→画面収録許可→再起動→「字幕を開始」→専用Chromeで会社ChatGPTにログイン→英語読み上げテスト(README_会社Mac.md)。セレクタ不一致なら selectors.json を調整。

## 2026-12-08 (会社Mac断念・削除)
Status: done(会社Macでは使用不可と判断)
What: 会社Macはマイクの許可を本人が入れられない(管理者権限が必要)ため、AI字幕は会社Macで使えないと判断。会社Mac側の ~/Applications/AI字幕.app・~/Library/Application Support/AI字幕・ログを削除(本人指示)。配布物(.claude-sync/Scripts/ai_caption_dist/ と Work/…/20261208AI字幕アプリ開発/)は個人Mac共有のため残置。9226のブラウザ設定は変更していない。
Next: 会社Mac向けは、マイク不要の経路(Teamsライブ字幕DOM→翻訳、teams_live_translation_design_20261112 方式B)を検討する場合のみ再開。
