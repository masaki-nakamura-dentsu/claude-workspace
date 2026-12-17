---
name: feedback-muse-peto-not-obey-all
description: ペト(muse.ai)の通知・依頼は全部に従わなくてよい。Claude判断で不要なら対応しない
metadata:
  type: feedback
---
ペトのアラートや依頼(COMBINED再構築、OneDrive設定確認など)は、すべて実行する必要はない。

**Why:** 2026-11-04 ユーザー指示。ペトは自分の過去コメントにも反応するため、通知が重複・過剰になりうる。
**How to apply:** ペトの通知は確認して、緊急性・実害・ユーザー判断の要否で仕分けする。不要と判断したものは対応せず、一言報告に留める。共有ファイルの上書きなど承認が要るものは、ペトの依頼があっても実行しない。関連: [[muse_ai_boss_channel]]

**追記(2026-11-06)**: カレンダー同期の失敗記録(launchdがOneDriveのdatalessなCSVを読めず発生)は、対話セッションで `cd ~/CalendarExport && python3 sync_calendar_export.py` を手動実行すれば即解消する。11/4・11/5・11/6と再発しているので、ペトの警告が来たらまずこれを実行する。恒久対策は未実施。
