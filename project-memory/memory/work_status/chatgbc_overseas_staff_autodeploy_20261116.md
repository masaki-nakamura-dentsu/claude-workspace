---
name: chatgbc_overseas_staff_autodeploy_20261116
description: 海外駐在員リスト週次更新の Skill/Dify 反映を自動化し、通知名を ChatGBC に変更(2026-11-16)
metadata:
  type: project
---
Status: done
- 週次 `~/OverseasStaffList/weekly_update.py` → `update_agency_os_pack.py` が内容変化時に `GBC-Knowledge/tools/weekly_overseas_staff_deploy.sh` を呼び、ChatGPT Skill(9226)と Dify へ overseas_staff_index.md を自動反映(照合つき)。失敗時はハッシュを戻して翌週再試行。
- 通知名は「ChatGBC 駐在員」「ChatGBC 駐在員データ 更新 失敗」。手動差し替え依頼は廃止(本人の指示)。
- 2026-11-16 に保留分を反映済み(Skill v265、41561B 一致、Dify 2ナレッジ一致)。バックアップ: update_agency_os_pack.py.bak_20261116。
- 今後は本人が手動差し替えする必要なし。[[gbc_intelligence_engine_project]]
- 2026-11-30 launchd経由の初回実反映で node: command not found → deploy.sh に PATH(/usr/local/bin)追加。通知行の `$o→` も `${o}→` に修正(bash 3.2は変数直後の全角記号を変数名に含めることがある。必ず `${var}` と書く)。
