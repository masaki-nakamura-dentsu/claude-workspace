---
name: agent-desktop-install-20261116
description: agent-desktop(Vercel Labs)を個人Macにbrew導入、会社Mac向けにrelay task-agent-desktopを起票
metadata:
  type: project
---

Status: done（個人Mac分）/ 会社Mac分は relay `task-agent-desktop` が pending

- 個人Mac: `brew install agent-desktop`（v1.3.1）。accessibility/screen_recording は granted。Finderの `snapshot --skeleton --compact` で動作確認。
- 権限は agent-desktop 本体ではなく**実行元アプリ**（VS Code/Terminal）に付ける。
- 会社Mac: brew不可のため GitHub Release バイナリを `~/.local/bin/` へ。指示は `.claude-sync/claude_relay/company_mac_inbox.md` の task-agent-desktop。
- 中村さんの期待: Salesforce等の自動操作でのフォーカス奪取を回避できるか。会社Mac側は評価のみ（本番変更・操作系は許可制）。CDPとは別レイヤーなので効果は未確定。

関連: [[company_mac_no_admin_no_homebrew]]
