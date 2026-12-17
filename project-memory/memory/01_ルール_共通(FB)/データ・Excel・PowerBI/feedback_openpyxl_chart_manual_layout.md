---
name: feedback_openpyxl_chart_manual_layout
description: openpyxlでExcelグラフを作るときはタイトル・凡例・プロット領域をManualLayoutで分ける(Excel実機で重なる)
metadata:
  type: feedback
---

openpyxlのグラフは `title.overlay=False`・`legend.overlay=False` と ManualLayout(タイトル→凡例→プロット領域の順に縦の帯)を指定する。

**Why:** 2026-11-27、JCI指定21社の折れ線グラフで社名と凡例がExcel上で重なり指摘された。LibreOfficeの描画確認では重なりが出ないので検出できない。
**How to apply:** グラフを作る時点で指定し、凡例の上下に余白を取る。LibreOffice描画だけで「重なりなし」と報告しない。
