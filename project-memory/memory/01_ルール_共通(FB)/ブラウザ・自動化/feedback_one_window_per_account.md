---
name: feedback_one_window_per_account
description: 1アカウント(ブラウザ)につきChromeウィンドウは1つだけ。作業はタブで行い、新規ウィンドウが必要なら理由を説明して本人の承認を得る
metadata:
  type: feedback
---

ボットChrome(d.co.jp等)は1アカウント=1ウィンドウ。複数作業は同じウィンドウ内のタブで行う。

**Why:** 2026-12-14、会社アカウントのChromeに4ウィンドウ(メイン15タブ+Outlook×2+Copilot各1タブ)が散らばり「邪魔」と指摘された。原因は Playwright の `context.newPage()` が CDP接続だと新規ウィンドウを作ること。
**How to apply:**
- 新規タブは `Browser` CDPセッションの `Target.createTarget {url, newWindow:false}` で開く。ただし「最後にアクティブだったウィンドウ」に入るため、ウィンドウが複数ある状態では意図したウィンドウに入らない(フォーカス奪取禁止なので bringToFront も使えない)。まずウィンドウが1つであることを確認する。
- 作業前に `Browser.getWindowForTarget` でウィンドウ数を数え、2以上なら余分なウィンドウのタブを閉じて集約。
- どうしても新規ウィンドウが要る場合は、理由を説明して承認を得てから。
- `context.newPage()` を使う既存スクリプト(outlook_cli/lib.js 等)は新規ウィンドウを作りうる。使うときは直後にウィンドウ数を確認。
関連: [[feedback_close_tabs_after_browser_work]] [[feedback_browser_automation_no_focus_steal]]

**対応済み(2026-12-14):** 共通関数 `.claude-sync/Scripts/browser_common/newtab.js` / `newtab.py` を作り、`newPage()`/`new_page()` を使っていた全スクリプト(outlook_cli/lib.js、live_translate、GBCWeeklyReport、globalq、word_transcribe、pipeline_save、mofa_risk、kgikpi_folder_sync、amazon_photos_web、expo_watch)を置換。修正前は各 `*.pre_newtab_20261214.bak`。新規スクリプトも必ずこの関数を使う。
