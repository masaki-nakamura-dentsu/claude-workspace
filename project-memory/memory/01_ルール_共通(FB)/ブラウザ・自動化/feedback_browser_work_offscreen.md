---
name: feedback_browser_work_offscreen
description: 通常のブラウザ作業は本人の画面を邪魔しない(前面に出さない・画面外/バックグラウンド)。前面に出してよいのはログイン画面だけ
metadata:
  type: feedback
---
ブラウザ作業(読取・API fetch・登録・タブ操作)は、本人の画面を邪魔しないよう画面外/バックグラウンドで行う。タブのactivateやアプリのactivateは、ログイン待ちのときだけ。2026-11-15本人指示。個人Mac・会社Mac共通。

**Why:** 作業中の画面を奪われると本人の作業が止まる。
**How to apply:** CDP接続はpage.evaluate(fetch)中心でフォーカスを動かさない。新規タブはバックグラウンドで開き(`/json/new`のみ、activateしない)、終わったら閉じる。ログイン待ちだけ [[feedback_show_login_screen_when_login_needed]] に従い前面表示。

**追記(2026-11-18 会社Mac・ChatGBC検証中)**: 共有ブラウザ9226で `context.newPage()` を何度も呼ぶ作業の最中に、ユーザーの画面でウィンドウが前面に出て他の作業の邪魔になった。ユーザーは画面外に動かし直し、「作業するときは邪魔にならないように」と再指示。
**How to apply:** タブは `newPage()` でなく `curl -X PUT localhost:<port>/json/new?<url>` でバックグラウンドに開き、`connectOverCDP` で既存ページを取って操作する。`bringToFront()`/activate は呼ばない。作業開始前にウィンドウ位置が画面外(-2500,-2500)か確認し、前面に出たら戻す。ブラウザは同じアカウントのものを1つだけ使い、タブで作業する。
