---
name: feedback_canvas_mcp_opens_default_browser
description: canvas-authoring MCPの認証は本人が普段使うブラウザ(既定Chrome)にサインイン画面を開く。事前の了解なしに呼ばない
metadata:
  type: feedback
---

2026-11-30(会社Mac)、canvas-authoring MCPの`connect`(login_hint=aicon)後の`sync_canvas`が、本人の既定ChromeにMicrosoftのサインイン画面(戻り先 localhost:1234/canvasmcp)を開き、30分無応答でタイムアウトした。本人が「私が普段使っているブラウザをあなたが操作している」と指摘。

**Why:** ブラウザはアカウント別に分ける厳守ルールがあり、本人のブラウザにaicon(部門共有)のサインインを出すのは違反。無応答の原因も画面に出ないので分からない(11/27のconnect長時間停止も同じ可能性、未確認)。

**How to apply:** このMCPを呼ぶ前に「サインイン画面が出る可能性」を伝えて了解を得る。`auth_flow=devicecode`でボット用ブラウザ(aicon=会社Macは9229)側で認証する方法を先に試す(未検証)。数分で返らなければ認証待ちを疑う。関連 [[browser_account_routing]]
