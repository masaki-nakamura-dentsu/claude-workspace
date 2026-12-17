---
name: project_powerapps_canvas_mcp_research
description: Power Apps canvasアプリをClaudeで低トークン生成する方法(Canvas Authoring MCP)の調査結果と会社Macのネット制約
metadata:
  type: project
---
pa.yamlは読み取り専用、pac canvas pack/unpackはdeprecatedのためmsapp手作りは不可。公式の Canvas Authoring MCP(microsoft/power-platform-skills, NuGet `Microsoft.PowerApps.CanvasAuthoring.McpServer`)を使う。前提: .NET 10 SDK、Studioで保存済みの空アプリ、共同編集ON、Studioタブ開きっぱなし。
会社Macの疎通: github.com / www.nuget.org / globalcdn.nuget.org / dotnetcli.azureedge.net = OK。api.nuget.org / registry.npmjs.org / builds.dotnet.microsoft.com = タイムアウト。
**Why:** DentsuCRM_GBCの案件作成・更新画面をPower Appsで作るため。
**How to apply:** SDKは azureedge から~/.dotnetへ、MCPと依存は www.nuget.org/api/v2/package/<id>/<ver> で手動DLしてローカルフィード化。詰まれば個人Macで実施。関連 [[overseas_office_ms365_crm_design]]。
**Sources:** learn.microsoft.com/power-apps/maker/canvas-apps/create-canvas-external-tools
