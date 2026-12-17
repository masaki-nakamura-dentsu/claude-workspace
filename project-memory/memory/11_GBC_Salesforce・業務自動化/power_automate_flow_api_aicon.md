---
name: power_automate_flow_api_aicon
description: aiconアカウントのPower AutomateフローをGUIなしでFlow API(bearer)で作成・更新・実行する低トークン方式。トークン取得・接続名・定義の書き方。
metadata:
  type: reference
---
- トークン: aicon用ブラウザ(CDP 9228)で make.powerautomate.com を開き api.flow.microsoft.com 宛リクエストの Authorization を取得(`~/.local/share/claude-playwright/get_flow_token.js <out>`)。環境 Default-fccbe2bf-88de-49c4-af92-1e9500cb29a4。
- フロー作成/更新: POST/PATCH `https://api.flow.microsoft.com/providers/Microsoft.ProcessSimple/environments/<E>/flows[/<id>]?api-version=2016-11-01`、body={properties:{displayName,definition,connectionReferences,state}}。実例=DentsuCRM_GBC/scripts/make_flows_api.py、~/.local/share/claude-playwright/make_chatgbc_grant_flow.py。
- 接続名: 既存フローの connectionReferences を一覧から流用(connections一覧APIは権限なし)。teams=shared-teams-eb103b50-…、office365、office365users、approvals(shared-approvals-d793ffa7-…)、sharepointonline。
- 承認: StartAndWaitForAnApproval(OpenApiConnectionWebhook, approvalType=CustomResponse, responseOptions)。結果は body/outcome。
- 手動実行: POST .../flows/<id>/triggers/manual/run、履歴は .../runs。PAに right/padLeft は無い。式の入ったアクション名リネーム注意。関連[[power_automate_gotchas]]
