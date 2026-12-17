---
name: f_client_work_in_client_folder
description: クライアント案件の成果物は最初から Work/Client/<クライアント名>/<日付案件名>/ に保存する(部署フォルダに作らない)
metadata:
  type: feedback
---

クライアント作業(Honda/Infosys案件など)の成果物は、`Work/Client/<クライアント名>/<YYYYMMDD案件名>/` に入れる。`Work/GBC_戦略企画部/` など部署フォルダに作らない。

**Why:** 2026-11-20、陳さん相談(Honda Global CX RFP)の成果物を GBC_戦略企画部 配下に作ったところ、ユーザーが手作業で `Work/Client/Honda/20261120陳さん相談_グローバルケイパ整理` へ移した。

**How to apply:** 案件のクライアントが分かる時点で `Work/Client/` 配下の既存フォルダ(例: Honda)を探して保存先にする。無ければ新規作成を提案する。work_statusやメモリ内のパスも新パスに更新する。関連: [[chen_infosys_honda_capability_ai_advice_20261120]]
