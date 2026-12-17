---
name: qbr-combined-forecast-stale-20261104
description: 11/4 QBRで「実績+A+B=389.5M(誤)」vs PBI「404.2M(正)」のズレ原因=COMBINED.xlsxのForecastシートが10/29スナップショットのまま。Salesforce 設定利益v2.1と突合しPBIが正と確定。QBR数字を出す前の確認手順と、8ファイル更新で確定した変換規則
metadata:
  node_type: memory
  type: project
---

# 経緯
S8/S10の着地見込を COMBINED Forecast(実績337.7+11-12月A/B 51.8=389.5M) で作ったが、PBIは404.2M。PBIが二重計上と疑ったが誤り。Forecastシートが10/29版(Oct-Dec A+B=68.68M)のまま未更新で、SF 11/4 9:47の設定利益v2.1(11-12月 A+B 66.55M)とPBIが完全一致。**QBRの見込数字は、COMBINEDを使う前にSalesforceレポートの取得日時とForecastの更新日(ファイル更新日時は別シート再構築でも変わるので当てにならない)を確認する。**

# 11/4に確定した変換規則(9/6バックアップを再現して0件不一致を確認)
- CAS見込/COMBINED Forecast: 設定利益v2.1(00O7F00000Ayt1TUAR)、年度=当年かつ月>=最新確定実績月+1。売上総利益=設定売総(Rev)。部署は"部"除去。
- 貢献実績: v2.3。COMBINED Actual=確度A・部署NS除外・金額=Att.Rev(計上)。貢献見込: v2.2全件、COMBINED Forecast=確度X除外かつ計上=0・金額=Att.Rev(ABC)。
- Pitch-List: Raw!A2に source D列以降を値貼り。空文字セルを実際の空文字で保つこと(openpyxlは落とすので、Formatted側が0表示になる→XMLにinlineStr空を補う)。
- openpyxl保存後のExcel再計算は osascript で `update links do not update links` + calculate full。PDF書出し(save as PDF)はタイムアウトしやすい。
[[qbr_cas_mikomi_source_report]] [[feedback_openpyxl_formula_sheet_extend]]
