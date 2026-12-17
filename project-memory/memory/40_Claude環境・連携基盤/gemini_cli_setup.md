---
name: gemini_cli_setup
description: 会社MacのGemini CLI導入状況と呼び出し方（~/.npm-global、API key認証、空ディレクトリで実行）
metadata:
  node_type: memory
  type: reference
  originSessionId: fbcdba2e-b97e-4a1a-8771-14f01c8e6d27
  modified: 2026-11-17T00:35:41.859Z
---

- 2026-11-17 導入。`/usr/local` は権限不足のため `npm install -g --prefix ~/.npm-global @google/gemini-cli`（v0.68.0）。実行は `~/.npm-global/bin/gemini`（PATH未設定）。
- 認証: 環境変数 `GEMINI_API_KEY`（有効確認済み）。`~/.gemini/settings.json` に `security.auth.selectedType=gemini-api-key` を設定。
- 非対話: `gemini --skip-trust -m <model> -p "指示"`。**空のディレクトリで実行**（/tmp 等だとスキャンで固まる）。
- `gemini-2.5-flash` は新規ユーザー不可。推奨は `gemini-3.8-flash`。
- 初回テストは 503（Google側の混雑）で応答未確認。再試行が必要。

**Why:** 本人が Claude Code から Gemini を呼びたい意向。
**How to apply:** 呼ぶ前に作業用の空ディレクトリへ cd、完了はバックグラウンド+出力ファイルで確認。API課金は事前確認。関連: [[browser_account_routing]]

## 2026-11-17 追記: CLI経路は不可
- API key(AI Studio)は無料枠20回/日で枯渇、かつ本人はAI Studio利用不可。
- Googleログイン(oauth-personal)は電通Workspaceアカウントが `RESTRICTED_DASHER_USER`（個人向け無料Code Assist対象外）で不可。使うには会社のGoogle Cloudプロジェクト+Code Assistライセンスが必要（管理者案件）。
- 代替: Gemini Web画面をCDPブラウザ(電通=9231)で操作。settings.jsonは oauth-personal のまま。

## 2026-11-17 解決: Web経由で動作確認済み
- `node ~/.local/share/claude-playwright/gemini_ask.js "質問"`（会社Mac、9226=dentsu共有ブラウザ、既定。`GEMINI_PORT`で変更）。新規タブをバックグラウンドで開き、回答テキストを標準出力し、タブを閉じる。「OK」テスト成功。
- 既存のGemぺージ(gemini.google.com/gem/...)のタブは触らない。平日9:00頃〜のSalesforceパイプライン時間帯は避ける。
- 個人Macでは9231(dentsu-work-bot)で電通Geminiにログイン済みか要確認。

## 2026-11-17 画像生成も実装・確認済み
- `node ~/.local/share/claude-playwright/gemini_image.js --prompt ... --out ... [--ref ...] [--gem URL] [--chat URL]` で Gemini Web から画像生成→保存(テキストのみ/参考画像つきとも成功、タブは自動で閉じる)。
- ユーザー要望: 画像生成が主用途(Global Q 4コマ漫画もGemini)。今後も頼まれたら自分でこの経路を使う。
- 手順・落とし穴は skill `gemini-web-direct` に保存。Gem経由(`--gem`)は未テスト。
