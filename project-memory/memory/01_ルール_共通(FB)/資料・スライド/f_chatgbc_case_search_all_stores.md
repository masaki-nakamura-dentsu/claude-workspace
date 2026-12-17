---
name: f-chatgbc-case-search-all-stores
description: ChatGBCの事例出し分け: データソース指定なしの通常出力はアレココ・dentsudot・LTW優先で全ストア、ユーザーがソース(Salesforce等)を指定したらそのソースのみ
metadata:
  type: feedback
---
通常の事例出し(ソース指定なし): アレココ(GBCarekoko)→dentsudot→Love the Work→Salesforce案件の順で全ストアを併記し、Salesforceだけにしない。
ユーザーが「Salesforceから」など**データソースを指定したら、そのソースのみ**で出す(他ストアを足さない)。Salesforce表には「○年○月○日時点・最新はSalesforceで」の注記を付ける。
**Why:** 2026-10-30、SF抽出ルールをSF限定で書いて指摘→全ストア強制に直したらまた指摘。中村さんの意図は「通常アウトプットの事例の出し方」と「指定時は指定どおり」の使い分け。
**How to apply:** ChatGBCのルールは(A)ソース指定=そのソースのみ (B)指定なし=優先順で全ストア、の2本立てで書く。[[agency-os-deploy-tools]]
