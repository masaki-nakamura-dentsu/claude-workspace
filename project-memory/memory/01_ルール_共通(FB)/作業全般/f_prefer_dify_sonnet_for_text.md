---
name: f-prefer-dify-sonnet-for-text
description: 文章の下書き・推敲(字幕なども)は最初から会社DifyのSonnetに回す
metadata:
  type: feedback
---

字幕・案内文などの文章作成/推敲は、Claude本体で書き切らず会社DifyのSonnetを使う。2026-11-26、GBC_CAS動画の字幕を本体で書いていたら「なるべくDifyのSonnet使ってね」と指摘された。

**Why:** Dify費用は会社負担で、Claude Codeの使用量を節約できる(グローバルCLAUDE.mdのルール)。
**How to apply:** 文章だけを返してもらう作業は、書き始める前に `.claude-sync/Scripts/dify_llm/dify_llm.py -m sonnet` へ。画面内容の読み取りやファイル操作は本体。
