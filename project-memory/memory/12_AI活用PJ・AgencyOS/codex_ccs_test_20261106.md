---
name: codex-ccs-test-20261106
description: 会社MacのCodexでCCS(Audience Builder)取得を試した結果。ポリシーで不可、取得はClaude Codeで行う
metadata:
  type: project
---
- 2026-11-06 会社Macで、Codex(VS Code拡張)から ab_client.js surveys を9226に対して実行する試験。
- 結果: curlは組織ポリシーで拒否。nodeは実行できたが、connectOverCDPがプロキシ(proxy1.dentsu.co.jp)経由で名前解決失敗。NO_PROXY付き再実行はCodex側が「プロキシ回避」として拒否。→ 会社MacのCodexではCCS取得不可。
- Claude Codeでは同日 `surveys 142`(約19.8KB)取得成功。CCS取得はClaude Codeで行う。
**Why:** 局の管理ポリシーがローカルブラウザ経由のデータ取得を止めている。Playwright MCP無効化(2026-10-29)と同系統。
**How to apply:** Codex向け配布物にCCS取得手順を入れない。必要なら管理者に localhost:9226 利用とlocalhostのプロキシ除外の可否を確認。ポリシー回避策は提案しない。関連 [[dentsuconnect_ccs_migration]]。手順書: GBC-Knowledge/ccs_source/audience_builder/Codex_CCS取得テスト_20261106.md
