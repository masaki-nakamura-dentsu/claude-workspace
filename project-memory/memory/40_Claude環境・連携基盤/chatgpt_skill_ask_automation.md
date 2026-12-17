---
name: chatgpt-skill-ask-automation
description: ChatGPTのChatGBC Skillへ質問を自動送信して回答を取る経路(会社Mac 9226)。UI変更点・承認の罠
metadata:
  type: reference
---

経路: `GBC-Knowledge/tools/chatgpt_ask_skill.js "質問" 出力.txt`(会社Mac、CDP 9226=会社ChatGPT Enterprise。playwrightは ~/.local/share/claude-playwright)。流れ: 新規タブ→モデルボタン→ArrowRight×2で思考量High→入力欄クリア→`@ChatGBC`→Enter(先頭のSkill選択)→質問→送信→回答安定待ち→タブclose。Codex経由はSkill呼び出し不可＋会社MacはCodex不可([[codex_ccs_test_20261106]])のため不採用。

**2026-11時点のUI**: 入力欄は div.ProseMirror、Skill表示名は「ChatGBC」(@ChatGBC)、思考量は5段(Instant/Medium/High/Extra High/Pro)、下書きが保存されるので送信前に Meta+A→Backspace。process.exit(0)しないと connectOverCDP が終わらない。
**罠**: Skillをpushすると chatgpt.com/skills で「要レビュー」になり @候補に出ない→「スキルを承認」が必要(承認は本人許可を得て押す)。関連 [[chatgpt_web_automation]] [[codex_cli_direct_instruction]]
