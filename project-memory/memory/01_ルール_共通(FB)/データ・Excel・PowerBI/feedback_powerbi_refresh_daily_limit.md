---
name: feedback_powerbi_refresh_daily_limit
description: PowerBIのデータ更新(refresh)は1日の回数上限があるので、頻繁に実行しない。429が出たら再試行ループを回さず止める
metadata:
  type: feedback
---

データセットの更新(enhanced refresh / 今すぐ更新)は1日の回数に上限がある。頻繁に行わない。

**Why:** 2026-11-17 に q3_metrics 更新が429(retry-after 120s)を4回連続で返した。本人から「1日の更新回数に上限があるはず。頻繁にやらないで」と指摘された。2分間隔の自動再試行は上限を悪化させるだけ。

**How to apply:** 更新は、データを全部そろえてから1回にまとめる。429が出たら自動リトライを止め、本人に伝えて時間をおく(翌日など)か手動更新を相談する。レイアウトだけの変更は updateDefinition で足り、refresh は不要。関連: [[feedback_powerbi_browser_only]]
