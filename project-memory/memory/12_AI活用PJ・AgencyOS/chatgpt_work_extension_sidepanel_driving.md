---
name: chatgpt-work-extension-sidepanel-driving
description: ChatGPT Work(拡張機能)のブラウザ操作をClaude/CDPから起動して検証する方法と、わかった挙動(サイドパネル経由が必須)
metadata:
  type: reference
---
- 拡張(ChatGPT v1.26)のサイドパネル=`chrome-extension://hehggadaopoacecdllhhajmbjkdcmajg/codex-work-sidepanel.html`。自分用タブで開き、iframe(chatgpt.com/?surface=browser_side_chat)の入力欄にfill→Enterで、Workがブラウザ操作する。chatgpt.com通常画面では操作できない。
- 実績: 新規タブで社内ページを開いて読み取り→タブを閉じる、まで成功(2026-11-19)。詳細は [[work_status/chatgpt_work_browser_feasibility_20261118]]。
- 注意: 操作対象を「新規タブのみ・既存タブ不可・クリック入力なし」と明示して頼む。共有ブラウザ9226では他処理と干渉しうる。関連 [[browser_account_routing]] [[shared_bot_browser]]
