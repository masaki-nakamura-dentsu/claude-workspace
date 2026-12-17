---
name: obsidian_daily_task_setup
description: 個人MacのObsidian(Obsidian/Obsidian vault)に Tasks+Calendar+デイリーノート+Claude Code日次ログを構築した内容と場所
metadata:
  node_type: memory
  type: project
  originSessionId: b2bf5d0a-61df-4e72-b324-383b9dd4d64b
  modified: 2026-10-29T13:00:59.462Z
---

2026-10-29 構築。参考動画 https://youtu.be/Ld8_OM3Gwfo (Rei×Daikiさん「Obsidianタスク管理術」)。

- vault: Claude同期フォルダ `.claude-sync/project-memory/memory`（memory vaultに統合済み。旧 `Obsidian/Obsidian` vaultは空のまま残置）。Daily/は.gitignoreの許可リスト外なのでGitには載らない
- プラグイン: Tasks / Auto Link Title / auto-template-trigger（既存）+ Calendar（追加）
- `Daily/YYYY/MM/YYYY-MM-DD.md`（年/月フォルダのツリー、daily-notes.json format=`YYYY/MM/YYYY-MM-DD`。テンプレ `Templates/デイリーノート.md`）、`タスク.md` にToday/Upcoming/Inbox集約クエリ
- Claude Codeログ: 共通スクリプト `.claude-sync/Scripts/obsidian/obsidian_daily_log.py` を UserPromptSubmit(prompt)/Stop(stop) hookから呼ぶ。記録は機種別 `Daily/ClaudeLog/YYYY/MM/YYYY-MM-DD_個人Mac|会社Mac.md`（Dropbox競合回避）で、日次ノートから `![[…]]` 埋め込み。`backfill` モードで過去jsonlから再生成（冪等）。個人Macは2026-10-29に30日/416件を遡及済み。会社Macへはrelay task-026で依頼済み
- 動画のDiscord連携/Raycast/TaskForge は未導入（必要なら別途）

**Why:** その日何をやったかを日ごとに見返したい要望。
**How to apply:** ログ形式変更や不具合は上記スクリプトを直す。会社Macはtask-026の完了待ち。

## 2026-10-29 追記: タスク別ログ・遡及範囲
- ログは `#### 🗂 タスク名 <!--sid:xxxx-->`（=Claude Codeセッション、AIタイトル）の下に時刻付き依頼と✔結果。Stop hookで見出しをai-titleに更新。
- `Daily/ClaudeLog/YYYY/MM/YYYY-MM-DD_作業記録.md` は work_status（Claude自身のタスク別記録）由来で機種共通。`obsidian_daily_log.py worklog` で全再生成（Stop hookで当日分も更新）。
- 遡及限界: Claude Codeのtranscriptは約30日（個人Macは2026-09-12〜）しか残っておらず、2026年初〜7/7は復元不可。7/8〜9/11は work_status 由来の作業記録のみ。

## 2026-10-30 会社Mac導入済み
- hookは共有settings.json経由で反映済み（`$HOME/*Dropbox/…` glob+`exit 0`。パス直書き禁止は feedback_no_hardcoded_machine_paths）。backfill実行: 26日分/1078件/325タスク（最古2026-09-03）。
