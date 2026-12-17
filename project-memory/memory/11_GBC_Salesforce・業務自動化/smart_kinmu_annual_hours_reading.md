---
name: smart_kinmu_annual_hours_reading
description: スマート勤務で年間総労働時間(2000h目標の判定値)を読む場所と取得手順。評価シートKPI用
metadata:
  type: reference
---
- 画面: 入力タブ→日パネル内「年間総労働時間予測」(例 2026-11-18時点 1885:42)。勤務累計/作業累計タブには無い。
- 森田和馬さんへの2026-01-13の質問: 同欄は『その年の年間予測』、前年の確定実績は別の赤枠欄(その年の1月時点では前年実績を見る)。
- 取得: 会社Mac 9226で新規タブ→smtkin→「入力」クリック→dateChange('','YYYYMMDD')→innerText。Node24標準WebSocketでCDP可(wsモジュール不要)。使用後タブclose。
関連: [[smart_kinmu_personal_registration]] [[attendance_rate_2026]]
