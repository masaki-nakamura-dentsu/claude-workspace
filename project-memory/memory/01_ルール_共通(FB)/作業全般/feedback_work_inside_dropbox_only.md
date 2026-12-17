---
name: feedback_work_inside_dropbox_only
description: 作業フォルダ・中間ファイル・スクリプトは必ずDropbox内(案件フォルダ配下)に置く。~/Movies等のローカルに置くとMacが止まったとき引き継げない
metadata:
  type: feedback
---
個人Macが止まった際、BX塾動画の英語化(~/Movies/BX_EN_20261216)がローカルのみで、会社Macで引き継げず作り直しになった(2026-12-16)。

**Why:** どのMacでも作業を再開できるようにするため。ローカルだけにあるデータは、そのMacが止まると失われたのと同じ。
**How to apply:** 新規作業は案件フォルダ配下の `作業/`(または `work/`)に作る。中間ファイル(フレーム・音声・チャンク)も同様。Dropbox同期が重い巨大中間物だけ最終納品後に `_old` へ移しオンライン専用化(`dbx_offline.py --online`)。スクリプトの参照先も相対パスにし、他Macの絶対パスを書かない。引き継ぎメモを作業フォルダに置く。[[feedback_project_folder_structure_old_inside]]
