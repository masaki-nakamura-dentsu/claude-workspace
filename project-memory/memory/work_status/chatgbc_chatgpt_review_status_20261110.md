---
name: chatgbc_chatgpt_review_status_20261110
description: ChatGBC ChatGPT版が「要レビュー」表示 → ユーザーが承認、API上 safety_check_status=approved を確認
metadata:
  type: project
---
Status: done
- 2026-11-10 ユーザー「ChatGPT版が要レビュー、修正して」→調査中に「私の方で承認しました」。
- 確認(9226、dentsuアカウント): hazelnuts API で safety_check_status=approved、enabled=true、latest_version 249(2026-11-10 11:50 JST更新)、safety_scan risk_score 2/label data_transfer。10/15時点の blocked は解消。
- 要レビューはSkillの安全性チェック(承認待ち)表示と判断。コード/指示文の修正はしていない。再発したらチャット画面で承認ボタン。関連[[agency-os-deploy-tools]]
