---
name: rea_reverse_engineering_tool
description: 他アプリの内部コマンド・スクリプトAPI・ファイル構造を調べるときはREA(rea-agents MCP)を使う。導入状況と注意点
metadata:
  type: project
---

REA (github.com/morluto/rea, npm rea-agents 6.7.0) を2026-11-24に個人Macへ導入。Claude Code / Codex / Claude Desktop / VS Code / Copilot CLI にMCP登録済み、スキル `reverse-engineer-anything` は ~/.claude/skills。設定バックアップは各設定ファイルの `.rea.backup`。

**Why:** Premiere等のアプリの内部コマンド・スクリプトAPI・プラグイン通信・ファイル形式を調べる作業が多い（例: [[feedback_minimize_screen_capture]] と無関係に、pprbridgeのようなAdobe CLI連携）。本人から「今後は調査にREAを使って」と指示。
**How to apply:**
- 他アプリの内部仕様調査は、まずREAのMCP/スキルを使う。REAはアプリを操作する道具ではなく調べる道具。実際の操作は既存のExtendScript/CEP等で行う。
- ネイティブ解析エンジン: Ghidra 12.1.4を ~/tools/ghidra_12.1.4_PUBLIC に導入済み(2026-11-24)。REAは12.1.xが必要で12.2は不可。JDK21は brew openjdk@21。配布zipにmac arm64のデコンパイラが無いため、Decompiler/src/decompile/cpp のMakefileを -arch arm64 に書き換えてビルドし os/mac_arm_64/decompile に配置した。GHIDRA_INSTALL_DIR/JAVA_HOMEは各クライアントのREA MCP設定のenvに登録済み。Ghidra更新時は同じ手順が必要。Hopper(有料の可能性)は事前確認。
- JS/Electron/.NETの静的解析はエンジン不要。
- 商用ソフトのバイナリ解析は利用規約に注意。自分のprojファイルや同梱JS/ExtendScriptを読む範囲が安全。
- Claude Desktopの設定変更は完全終了してから行う。
- 更新: `rea update` または `npx rea-agents@latest setup`。
- 動作確認済み(2026-11-24): Ghidra経由でarm64バイナリのopen/list_procedures/procedure_pseudo_codeが成功。ユニバーサルMach-Oはそのまま開けないので、`lipo -thin` でスライスを切り出してから開く（arm64eスライスは arm64指定でlipo不可の場合あり）。
