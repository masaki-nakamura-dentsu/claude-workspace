---
name: startupworkreg-teams-start-disabled
description: 会社Mac起動時のTeams始業(出勤報告)自動押下を2026-11-06に廃止。勤務登録(smtkin)のみ毎朝自動
metadata:
  type: feedback
---
出勤報告(Teams「1-1. 出退勤報告用」の始業ボタン)はユーザーが手動で行う。Claudeは自動化しない。勤務登録(スマート勤務)は毎朝自動。

**Why:** 自動押下が繰り返し止まる/二重登録になるため(11/2,4,5,6)。ユーザーの指示(2026-11-06)。
**How to apply:** `~/StartupWorkReg/run.sh` の Teams 工程は削除済み(バックアップ `run.sh.bak_20261106`)。`teams_start.js` は残置だが呼ばない。出勤報告の自動化を提案し直さない。関連 [[company_mac_startup_automation]]。
