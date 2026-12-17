---
name: feedback_smartkinmu_no_delete_overwrite
description: スマート勤務の勤務登録は削除できない。不要なブロックは別の作業内容で上書きして消す(本人指示 2026-12-09)
metadata:
  type: feedback
---

スマート勤務の登録済みブロックは削除不可(UIにも削除ボタン無し、クライアント側で消して再登録してもサーバーで復活)。**消したいときは別の作業内容で同じ時間帯を上書き登録する**。

**Why:** 12/8の総合P定例(14-15時)の誤登録を消せず試行錯誤した末、本人が12/8を入れ直して解決。削除を試みる手順は無駄。
**How to apply:** 勤務登録の誤り訂正は「削除」ではなく「上書き」で提案・実行する。無人実行(`~/StartupWorkReg/smtkin_prompt.md`)の修正でも同様。関連 [[serbia_expo_nippo_daily]] [[smart_kinmu_personal_registration]]
