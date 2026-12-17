# live_translate — ChatGPT音声モードの翻訳文をTeamsチャットへ自動投稿
会社Mac(d14461)の共有ブラウザ(CDP 9226)で動く。ChatGPT Enterprise と Teams はログイン済み前提。

## 使い方
1. 投稿経路の確認(自分宛てに1件送るだけ):
   `node bridge.js --self --test-post "テスト"`
2. 通し確認(dry-run: 投稿せず画面ログのみ。まず自分宛てで):
   `node bridge.js --start-voice`   → 専用ChatGPTタブを開き、通訳指示を送って音声モード開始。訳文が端末に出る
3. 本番: `node bridge.js --start-voice --post --chat "会議チャット名"`(会議チャットは参加者全員に見える)
   自分宛てで試す: `--post --self`

## オプション
--chat 宛先(完全一致→部分一致、複数該当なら停止) / --self / --post / --prefix "🌐 " / --settle 2500(訳文が止まってからms) / --cgurl 既存タブのURL断片 / --port 9226

## 注意
- 相手音声は「スピーカー→マイク」で拾う前提(ヘッドホンだと拾えない)。
- 音声モードの画面DOMは未検証の想定(data-message-author-role=assistant)。ずれたらここを調整。
