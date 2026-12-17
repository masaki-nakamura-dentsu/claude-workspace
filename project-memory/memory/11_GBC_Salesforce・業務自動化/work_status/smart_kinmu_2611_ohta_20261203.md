---
name: smart_kinmu_2611_ohta_20261203
description: 太田さんの11月実績スマート勤務データ(12/3受領)から2611のcleansedを生成
metadata:
  type: project
---
Status: done
2026-12-03: 太田さん12/3 14:27の「11月実績スマート勤務データ」(9部門、AP1も正しく11月名)を受信箱`2026-12-03_0527_受信分`から取得。ローカルscratchで`make_gbc_cleansed.py`(前月=202610_更新版指定)実行→OneDrive `2611/`へ配置。713行、W=1:646/W=0:67、ずれなし。下書き・返信は未作成(ユーザー確認待ち)。`_receive_and_process.py`は使わず手動手順(2610と同じ)。[[smart_kinmu_2610_ohta_20261117]] [[gbc_smart_kinmu_automation]]
2026-12-03追記: ユーザー指摘で make_gbc_cleansed.py に finalize_format_view を追加(T列を全行数式、11行目固定=A11先頭+ySplit1、列グループD:G/I/M/O:Qを閉じる)。2611を再生成。W=1:620/W=0:93(T数式化で変化)。今後の月も自動適用。

2026-12-08: 太田さん12/8 14:15「RE: 11月実績スマート勤務データ」の確認済み版(713行・W全1)を受領→`2611/202611_GBC_to cleansed_更新.xlsx`。Excel_To_TableauCSV.pyで`GBC_clensed_2611.csv`(713行)を生成し2611/と`Datasource(SK)/`へ配置(旧CSVは2611/old_GBC_clensed_2611_確認前_20261208.csv)。残: Tableau抽出更新・公開(ユーザーGUI作業)。太田さんへは確認済み受領の一言返信が任意。Status: done
