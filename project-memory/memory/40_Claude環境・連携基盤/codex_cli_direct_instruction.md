---
name: codex-cli-direct-instruction
description: ClaudeからCodexへ直接指示（画像生成含む）する経路。VS Code拡張同梱のcodex exec + ラッパー codex_run.sh。ChatGPTブラウザ操作より優先
metadata:
  type: reference
---

2026-11-16 個人Macで整備・動作確認済み（テキスト応答、画像生成=1254x1254 PNG）。

**経路**: `.claude-sync/Scripts/codex/codex_run.sh <作業dir> "<指示>" [参考画像...]`。最終メッセージをstdoutに返す。codex本体は PATH に無く、VS Code拡張 `~/.vscode/extensions/openai.chatgpt-*/bin/macos-aarch64/codex`（スクリプトが最新版を自動検出）。認証は ~/.codex/auth.json（ChatGPTログイン、企業ワークスペース）。

**画像生成**: 指示文に「画像生成ツールで〜を作り、<dir>/xxx.png として保存」と書く。Codexが ~/.codex/generated_images/<session>/ から作業dirへコピーする。参考画像は `-i` 相当で第3引数以降に渡す。

**注意**:
- `codex exec` は stdin が非ttyだと入力待ちで固まる→スクリプトは `</dev/null` 済み。直叩きするときも必須。
- 企業管理requirementsで approval_policy は OnRequest 固定（警告は無視してよい）。sandboxは workspace-write。
- 1回の呼び出しで約2万トークン消費（ChatGPT枠）。数十秒〜数分かかるので長いときは run_in_background。
- 旧経路（ブラウザChatGPT操作）は [[chatgpt_web_automation]]。Codex経由が使えない（枠切れ・ログイン切れ）ときのフォールバック。
