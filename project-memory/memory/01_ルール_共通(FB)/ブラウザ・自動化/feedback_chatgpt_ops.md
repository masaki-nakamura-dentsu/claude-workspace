---
name: feedback_chatgpt_ops
description: ChatGPT操作(自動操作・録画含む)は表示言語を英語・会社アカウント・送信前に添付/プロンプト入力を確認
metadata:
  type: feedback
---
ChatGPT(Web)は表示言語(設定>一般>言語)をなるべく英語にし、会社アカウントで使う。送信前に添付とプロンプト入力を確認する。

**Why:**
- 70e4c746(11/22)「ChatGPTは表示言語を英語に」「画像生成用プロンプトが入力されていない表示」、b71f8d7a(11/22)「添付画像がなく止まっている」「会社のアカウントを使って」。
- タイAI講習の動画撮影(ChatGPT画像生成を並べ録画)で画面が日本語だと講習の英語narrationと合わない。セレクタも日本語ラベル("ChatGPT に聞く")依存を避けたい(2026-11-22 本人指示)。

**How to apply:** まず skill codex-direct を試す。9229(会社)/9230(個人)など自動操作するChatGPTは、操作前に言語を English にしておく。セレクタは `#prompt-textarea` / ProseMirror を使い、日本語aria-labelに依存しない。送信前にプロンプト欄と添付を確認する。関連: [[browser_account_routing]]
