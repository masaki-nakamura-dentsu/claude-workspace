---
name: kgikpi-tiktok-livefest-lag-20261216
description: KGIKPIにTikTok LIVE Fest(AP2)の12月B見込が出ていなかった件。SF入力が前日17時更新の後だった時間差で、12/16 10:16の更新で反映を確認
metadata:
  type: project
---
Status: done

- 2026-12-16 本人質問「この案件がKGI/KPIダッシュボードに反映されないのは時間差か」→ 時間差。
- SF更新 12/15 18:01〜18:02(12月B: Group売総53.0M)。直前のPBI更新は12/15 17:01開始→17:31完了。次の更新 12/16 10:01→10:16 完了後、CAS見込・貢献見込・貢献実績の3表に12月B行(見込売総21.3M/貢献AB 39.75M)が入ったことをDAXで確認。
- 2027年3月B(Group売総200M/貢献150M)は貢献実績テーブルのみに存在。CAS見込・貢献見込は2026年分だけを持つ。
- 当日のSharePoint用PDFは09:41書き出しで反映前。
- 確認方法: `~/PowerBIExport/pbix/refresh.py status` で更新時刻、`q.py` で案件IDを検索し、SFの履歴時刻と比べる。関連 [[feedback_kgikpi_blank_anken_means_crosstable_lag]]
- 本人依頼で手動更新: pbi_source_check OK → 12/16 10:20開始→10:26完了(成功)。TikTok LIVE Festの12月A/B行も維持を確認。
