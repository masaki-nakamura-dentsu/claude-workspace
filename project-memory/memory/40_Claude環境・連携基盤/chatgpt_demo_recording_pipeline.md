---
name: chatgpt-demo-recording-pipeline
description: ChatGPT実演を録画して日本語解説動画(図解→実演→確認点)にする仕組みと落とし穴(2026-12-01)
metadata:
  type: reference
---
会社Mac `~/Movies/TipsDemo_202612/`。`record.js <id>`(jobs/<id>.json、9226の背景ウィンドウ、サイドバー・氏名・提案ボタンを隠してCDP screenshot連写) → `build_tip.py <id> out.mp4`(content.pyの台本、Kyoko音声+字幕+電通ロゴ/Confidential) → `qa.py`。
- ChatGPTは「Work」モードで開くことがある。「Chat」へ切替えて、Work表示なら中断する(lib.js)。2026-12-01の初回はWorkで実行してしまった。
- 回答完了の判定は assistant 発言の要素だけを見る。main全体は入力欄の案内文が入れ替わり続けて判定できない。
- 共有ブラウザの他タブのダイアログでPlaywrightが落ちる: ctx.on('dialog',()=>{}) と unhandledRejection を握る。
- 音声はamixを使わず1本の波形に配置し、書き出し後にsilencedetectで確認。
- 会社Difyはこの回線で直接はタイムアウト。`https_proxy=http://proxy1.dentsu.co.jp:8080` を付ける(ログイン切れではない)。
関連: [[feedback-training-video-diagram-intro-and-ja-check]]
