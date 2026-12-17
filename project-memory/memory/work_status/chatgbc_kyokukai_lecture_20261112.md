---
name: chatgbc-kyokukai-lecture
description: 局会(来週)向けChatGBC入門20分レクチャー資料の作成ログ
metadata:
  type: project
---
Status: in_progress (2026-11-12)
- 「ChatGPC」=ChatGBC(GBC局のAIエージェント)。最初ChatGPT一般説明と誤解釈→訂正を受け作り直し。旧版は「旧_ChatGPT一般向け版(誤解釈)」に退避。
- 成果物(Claude作業フォルダ/ChatGPT局会レクチャー/): ChatGBC入門レクチャー_20261112.pptx(16枚・ノート台本つき)、ダミーブリーフ_ひだまり麦茶ベトナム発売_20261112.docx(架空、予算・目標は未記載)。
- 「もともと持っている知識の一覧」=ChatGBC同梱の知見9種(5枚目)と解釈。
- 描画環境に日本語フォントなし→目視QA不可、文字幅概算のみ。デモ結果は捏造せず実演前提。
- 追記: 「ChatGPT版は電通フォーマットPPTX出力可」を新スライド(10枚目)と使い方カードに追加。計17枚。

## 2026-11-18 デモ録画
Status: in_progress
- 依頼: ダミーブリーフ(ベトナム麦茶)をChatGBC(ChatGPT版)に入れ、メニュー選択→PPTX出力までを画面録画。思考時間をカットし、Premiereで調整できる形にする。
- 方式: 会社Mac 9226のchatgpt.com新規タブ(背景)をCDP screencastで録画(フォーカス非奪取)。1回目は思考量がInstantに戻っていたため中断→「高(5段階の3段目)」を録画前に設定する処理を追加し撮り直し。
- 中間ファイル: ~/.local/share/claude-playwright/demo_rec/ (demo_run.js, rec_lib.js, build_video.py, make_xml.py, out_take2/)
- 注意: 録画に@入力候補(他案件Manulifeのファイル名)が数秒映る→マーカーでカット/ぼかし指示。1回目の試し送信チャット(Instant)がChatGPT履歴に1件残っている。
- 9:00のSalesforceパイプライン完了後に9226を操作した。

## 2026-11-18 デモ録画 完了
Status: done (内容は本人確認待ち)
- 成果: Claude作業フォルダ/ChatGPT局会レクチャー/デモ録画/ に、たたき台mp4(約88秒)・素材1(10分ノーカット)・素材2(25秒)・Premiere用XML・README_編集メモ.md・ChatGBC出力PPTX(電通16枚)。スライド本体は ChatGBC入門レクチャー_20261118.pptx(デモ頁を実際の流れに修正)。
- 実際の挙動: @chatgbc+ブリーフ+「類似事例と駐在員を調べて電通フォーマットのPPTXで」で、メニューは出ず1回でPPTXまで出力。考える時間は約7.5分(思考量=高)。前の試行でメニュー→「3と4」→Pの流れは、1回の回答で会話長さ上限に達し不可だった。
- 学び: ChatGPT UIの合成ペースト/insertTextは改行で即送信される→行ごとInsertText+Shift+Enter。思考量は再読込でInstantに戻る→毎回設定。DOMに data-message-author-role は無い→停止ボタン+"思考中"文字+本文長で完了判定。録画はCDP screencast(フォーカス非奪取)。
- 残: ChatGPT履歴に試行チャットが数件残る(削除は未実施、要確認)。入力候補に他案件ファイル名(Manulife)が映る→たたき台はカット済み。
- 2026-11-18 資料一式を Work/GBC_戦略企画部/…/20260814GBC知見集約プロジェクト/20261118局会説明/ に移動(旧 Claude作業フォルダ/ChatGPT局会レクチャー は空)。

## 2026-11-18 デモ録画(撮り直し・タイ版)
Status: done (本人確認待ち)
- 指示: ブリーフを添付し「このブリーフを検討して」だけ→選択肢→「PowerPointにして」までを録画、待ち時間は早送り。対象国はベトナム→タイ(バンコク)に変更、思考量は「中程度」。
- 成果(デモ録画/): ChatGBCデモ_タイブリーフ_待ち時間早送り_20261118.mp4(約79秒・返答待ち6倍速)、素材_タイブリーフ版_等速ノーカット_20261118.mp4。ブリーフ: ダミーブリーフ_ひだまり麦茶タイ発売_20261118.docx。ChatGBC出力はPPTX全11枚(未DL)。
- スクリプト: ~/.local/share/claude-playwright/demo_rec/demo_C.js, build_C.py(早送り)。
- 学び: ①完了判定は document.body.innerText長+入力欄の「停止」ボタン(button.bg-composer-primary[aria-label=停止], y>300。y=0に非表示の同名ボタンが常駐)。data-message-author-roleは無い。②メニューはボタン式/文字一覧の2形態あり。③ファイルはinput[type=file]へsetInputFilesで添付。④添付+簡単プロンプトではメニュー即表示(約13秒)。
- 残: ChatGPT履歴に試行チャット約10件残る(削除未実施、要確認)。
