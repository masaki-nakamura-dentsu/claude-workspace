---
name: feedback_arekoko_small_diff_claude_summarize
description: アレココ全コンテンツ月次で要約待ちが少ない月(30件以下)は、個人Mac/OllamaではなくClaude(会社Mac)が要約する
metadata:
  type: feedback
---

アレココ全コンテンツの月次更新で、要約が必要な差分が少ない月は、個人Mac+WindowsのOllamaを使わず、Claude Codeが直接要約して会社Macで完結させる(2026-11-16 本人指示)。

**Why:** 会社MacからOllama(192.168.0.11)に届かず、数件のために個人Mac・Windowsを起こすのは大げさ。11/16の差分は要約対象2件だけだった。
**How to apply:** monthly_update.sh は要約待ち<=30件なら `arekoko_source/pending_summaries_<日付>.txt` を出してTeamsにWARNを送り、全コンテンツ目録をその回は見送る。依頼を受けたら ~/arekoko_pages_all の該当 `<name>.json` を読み、同じ場所に `<name>.summary.json`(summary/topics/notes/model)を作る→generate_arekoko_catalog_all.py→Skill/Dify反映。31件以上は従来どおりOllama。形式は既存summary.jsonを参照。関連: [[arekoko_full_content_gap_20261113]]
