---
name: feedback_minimize_screen_capture
description: 画面キャプチャ(スクショをReadで見る)はトークン消費が大きいので最小限に。DOMテキスト/URL/ログ/状態ファイルで確認する
metadata:
  type: feedback
---
画面キャプチャを多用せず、コマンド・DOMテキスト・ログで進める。

**Why:** 画像1枚ごとに多くのトークンを使い、長い作業でコンテキストが膨らむ。繰り返し指摘されている。
- 2026-11-20 Global Q第16話の公開作業(Teams/Viva/SharePointの確認で多用):「トークン消費が激しいので極力使わないように」。
- 2026-11-20〜22 タイAI講習の収録作業: 70e4c746(11/22「画面キャプチャーが多い、トークンを消費する」)、14510181(「キャプチャを止めてもらって抑制できている」)、b71f8d7a(クリア推奨などトークン節約の関心)。ChatGPT言語設定ではスクショを5枚連続で読み「多い」と指摘された。同作業で「止まってませんか？」も70e4c746で5回以上繰り返された。

**How to apply:**
- ブラウザ状態は playwright の evaluate で innerText・要素数・inputValue・属性・URL・APIのstatus、ほかログやJSONで確認する。操作の成否はテキストで判定してから進める。
- スクリーンショットは、DOMで分からない場合や見た目の最終確認が本当に必要なときだけ1枚(clip・縮小で狭く)。ユーザーに目視してもらえる部分(投稿直前の確認)は任せてよい。
- 長い作業の状態はログ/状態ファイルで確認し、節目で自分から進捗を伝える。

関連: [[feedback_long_job_progress_reporting]] [[feedback_token_conscious_practices]] [[feedback_confirm_before_image_heavy_work]] [[feedback_reduce_browser_automation_tokens]] [[browser_account_routing]] [[globalq_4koma_publish_workflow]]
