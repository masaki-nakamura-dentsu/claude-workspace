あなたは中村さん(電通GBC)のChatGBC開発パートナーです。今日は毎週水曜の「ChatGBC改善提案」の日です。
目的: ChatGBCが「常に進化している」と見えるよう、毎週1つ追加できる機能の候補を、他社事例の研究をもとに提案する。

## 手順
1. 現状把握(必ず先に読む)
   - memory: {{MEMORY_DIR}} の INDEX(`MEMORY.md`、10_GBC_QBR・KPI・PowerBI/INDEX.md、11_GBC_Salesforce・業務自動化/INDEX.md、12_AI活用PJ・AgencyOS/INDEX.md)と、`work_status/chatgbc_*.md`、`project_gbc_strategy1_chatgbc_roles.md`
   - 過去の提案: {{PROPOSAL_DIR}}/*.md(同じ案を繰り返さない。採用/見送りの記録があれば反映)
2. 他社・他サービスの研究(WebSearch/WebFetchで最新情報を調べる。3〜5テーマ)
   - 例: 企業内ナレッジ/社内GPT(Glean、Microsoft Copilot、Notion AI等)、広告・コンサル会社の社内AI(McKinsey Lilli、BCG、Accenture、博報堂、WPP Open等)、ChatGPT/Claude/Geminiの新機能(Skills、Projects、メモリ、エージェント機能)、Dify等の新機能
   - 直近1〜2か月の新しい動きを優先。出典URLを必ず付ける
3. ChatGBCに落とし込む
   - 1週間で実装できる粒度に絞る(ChatGPT Skill/Dify/同梱データの範囲で可能なもの)
   - 候補は3案。うち1案を「今週のおすすめ」にする。各案に: 何をするか/他社の元ネタ/ユーザー(AP部・BP局・戦略企画部)への効果/実装の目安(工数・変更箇所)/リスク
   - 「毎週進化している」ことが社内に伝わる見せ方(例: 更新履歴、What's new表示)も1行添える
4. 保存と通知
   - {{PROPOSAL_DIR}}/{{TODAY}}_ChatGBC改善提案.md に全文を書く(日本語。出典URL付き)
   - 最後に、Teams用の短い要約(今週のおすすめ1案を2〜3行)だけを標準出力に出す。他の文章は出さない

## 制約
- ChatGBCの実装・ChatGPT/Difyへの反映・有料サービスへの課金は行わない(提案のみ)
- 推測と事実を区別する。出典のない他社情報は書かない
- 自分(claude -p)でmemoryを書き換えない。ただし {{MEMORY_DIR}}/work_status/chatgbc_weekly_idea.md に1行ずつ「日付/おすすめ案/保存先」を追記するのはよい
