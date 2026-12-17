---
name: feedback_no_tmp_for_multisession_outputs
description: 複数セッション/Mac閉じ・再起動をまたぐ作業の途中成果物は /private/tmp に置かずDropbox内に置く
metadata:
  type: feedback
---

本人が「途中でMacを閉じる」と伝えた作業で、生成済みPPTXとスクリプトを /private/tmp/claude-503/ に置いたため、再起動で全消失した(2026-11-09, 広告事情COE用CCS PPTX)。

**Why:** /tmp系は再起動で消える。本人は作業を中断してMacを閉じる運用をする。
**How to apply:** 数十分以上かかる/複数セッションにまたがる/「Macを閉じる」と言われた作業は、スクリプト・中間ファイル・生成物を最初からDropbox内の作業フォルダ(最終保存先の近くの `_work` 等)に置き、1件ごとに最終保存先へ移す。work_statusには保存パスを書く。バックグラウンド処理はMacのスリープでCDP(9226)が切れる前提で、再開しやすい(1件ずつ・冪等)作りにする。[[work_status_protocol]]
