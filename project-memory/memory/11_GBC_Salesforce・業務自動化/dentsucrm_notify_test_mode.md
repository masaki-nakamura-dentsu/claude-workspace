---
name: dentsucrm_notify_test_mode
description: DentsuCRM_GBCの変更通知メールはテスト配信中(aicon+中村のみ)。事務局への配信は本番開始の指示後
metadata:
  type: project
---

2026-12-01本人指示: 日次の変更通知メール(毎日9:00 JST)は、本番スタートまで矢野さんたちに送らない。宛先は aicon と masaki.nakamura のみ。本番開始後に事務局へ送る。

**Why:** 利用開始前の人にテストメールが届かないようにするため。
**How to apply:** フロー「DentsuCRM_変更通知(日次)」の宛先は本人の指示があるまで変えない。添付保管ライブラリ「案件添付保管」は事務局のみの権限を保つ。設定値の詳細は DentsuCRM_GBC/README。関連 [[overseas_office_ms365_crm_design]]
