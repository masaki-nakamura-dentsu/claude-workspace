---
name: feedback_oneoff_project_folder_date_prefix
description: 単発プロジェクト・タスク(依頼作業)用フォルダ名は先頭にYYYYMMDD(_)を付ける。恒常的/一般情報フォルダは付けない
metadata:
  type: feedback
---
単発プロジェクトのフォルダは `YYYYMMDD_名前`（例: `20261019_予算達成と稼ぐ力分析`）にする。恒常的なフォルダには日付を付けない。
タスク（依頼作業）用フォルダも同様（例: `20261120タイAI講習`）。日付付き＝タスク、という見分け方をしている。

**Why:** 2026-10-19、task-018で移したフォルダに日付がなく、ユーザーから指摘された。2026-11-20、タイAI講習でも同じ指摘（旧 feedback_task_folder_date_prefix を統合）。
**How to apply:** 単発の作業フォルダを作る・移すときは先頭に日付を付ける（Project_AI業務活用PJ配下など新規作業フォルダも同様）。日付は作成日または移動日にする。[[feedback_claude_work_folder_organization]]
