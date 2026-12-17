---
name: feedback-personal-mac-work-via-relay
description: 個人Macでやってほしい作業は、ユーザーにコマンドを渡すのではなく claude_relay の personal_mac_inbox.md にタスクとして書く
metadata:
  type: feedback
---

個人Macで必要な作業(launchd登録・スクリプト実行・再ログイン手順など)は、ターミナルのコマンドをユーザーに貼らせず、`.claude-sync/claude_relay/personal_mac_inbox.md` に `Status: pending` のタスクとして書く。

**Why:** 2026-11-02、ChatGBC月次更新の対応で、個人Macでの作業をコマンドでユーザーに渡していたところ「Taskで個人Macに伝えて」と指示された。個人Mac側のセッションが自動で拾う仕組みがあるため。

**How to apply:** 書式は claude_relay/README.md の task-NNN。実行にユーザー許可が要るもの(launchd登録・再起動など)は Instruction に「許可を得てから」と明記する。ユーザーが手を動かす必要があるもの(CCS等への再ログイン)だけは、ユーザーに直接伝える。関連 [[mac_handoff_relay]]。
