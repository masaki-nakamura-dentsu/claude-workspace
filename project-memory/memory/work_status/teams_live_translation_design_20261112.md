---
name: teams_live_translation_design_20261112
description: Teams会議の日英リアルタイム翻訳の設計検討（方式A標準/B字幕DOM取得/C音声認識）
metadata:
  type: project
---
Status: open
- 2026-11-12 会社Mac: 方式比較を提示。推奨=B(Teamsライブ字幕DOMをCDP9231で取得→翻訳→自分用オーバーレイ)。会社Macは管理者権限なしのため音声ドライバ方式は避ける。
- 未決: 出力先(自分のみ/全員)、機密(Claude API可否 or Ollama)、A(Teams標準の翻訳字幕)の可否確認。
- 年末調整11/12 17:30リマインド済み。
- 2026-11-17: ユーザー案「ChatGPTのマイク入力でライブ翻訳→Teamsチャットに貼る」を検討。自分の声のみ可、相手音声は会社Macでドライバ不可のため不可(別端末で拾う回避策あり)。字幕DOM方式(B)を継続推奨。未決: 貼り付け先(自分宛/会議チャット)、翻訳エンジン(ChatGPT/Claude API)。
- 2026-11-18: ユーザー「以前ChatGPTはPC内音声も拾えた」。前回の「相手音声は拾えない」は訂正(ChatGPT Record=Mac版β/ブラウザのタブ音声共有なら取れる可能性)。未確認: 過去に使った手段(アプリ/ブラウザ、Record/音声モード)、会議中に翻訳文が画面へ出たか。次: 5分テスト(Teams Webタブ音声→ChatGPT通訳→画面テキストをCDPで読む→Teamsへ貼る)。電通アカウント(Enterprise)利用可否も確認。
- 2026-11-18: ユーザー回答=前回はブラウザのChatGPT音声モードで、別ブラウザの動画音声も拾い、翻訳文はChatGPT内に表示→手動コピペでTeamsチャット。電通アカウントへの音声送信OK。自動化(コピペ部分)を実装。
  - 実装: `.claude-sync/Scripts/live_translate/bridge.js`(+README)。9226共有ブラウザで専用ChatGPTタブを開き assistantメッセージ増分を監視→Teamsチャットへ投稿。既定dry-run、--postで実投稿、宛先は一意に決まらなければ停止。
  - 確認済み: Teams自分宛て投稿(--self --test-post)が実際に届くこと。未確認: ChatGPT音声モードのDOM(assistantメッセージとして出るか)・マイク権限・通訳指示の効き方(要ユーザーのライブテスト)。
- 2026-11-18 16:15: ライブテスト(会社Mac, 9226, 画面表示)。ChatGPT音声モードは通訳動作し、訳文DOMは `[data-content-search-unit-key$=":assistant"]`(見出し「ChatGPT の発言:」を除去)で取得可。bridge.jsを修正(Work/Chatモード切替・訳文ID管理・断片を1投稿に束ねる)。
  - 課題: マイク方式は周囲の雑音・会話を拾い訳文に混入(ユーザー指摘)。実会議での使用はスピーカー→マイクの音質・雑音に依存。
  - 音声モードは終了・テストタブは閉じ済み。未実施: 会議チャット宛て投稿のライブ確認、「その時の会議」自動特定(Outlook予定→チャット名)。代替案: Teamsライブ字幕DOM(雑音に強い)→翻訳。
