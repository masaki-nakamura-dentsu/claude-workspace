---
name: cas_expense_ju_and_receipt_rules
description: CAS経費の差戻し(2026-12-01)で確定した、一般経費のJUと立替の領収書のルール
metadata:
  type: feedback
---
- 案件に紐づかない一般経費(書籍・ツール等)のJUは所属部署のビジネス開発費(戦略企画部=1000036792)。総掛は交通費・会議費・交際費・郵便輸送。
- 立替の証憑はINVOICEだけでは不可。本人が支払ったと分かる領収書(無ければカード利用通知/明細+注文確認)を添付する。

**Why:** 書籍代の申請を業管の中牧さんが差戻した(2026-12-01)。GBCマニュアルは書籍購入費を「生活費」の例に挙げており、総掛とも読めるずれがある。
**How to apply:** CAS入力の前にJUと証憑を確認。GBC_CASスキルにも反映済み。画面操作は [[cas_expense_ui_and_chatgpt_work_sidepanel]]。
