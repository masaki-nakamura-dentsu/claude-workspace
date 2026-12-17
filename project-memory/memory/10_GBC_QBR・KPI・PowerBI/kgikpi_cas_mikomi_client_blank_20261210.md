---
name: kgikpi-cas-mikomi-client-blank-20261210
description: KGIKPIのCAS見込_案件別内訳などでクライアント名が空欄の原因(Salesforce側Account名が変換表Listに未登録)と、2026-12-10に187件追記した対応
metadata:
  type: project
---

**症状**: CAS見込_案件別内訳(表の列=`CAS見込[クライアント名_調整後]`)でクライアント名が多数空欄。
**原因**: `CAS見込`はSalesforce Account名を`クライアント名変換`(Client Name_CAS_SF_FY22 TO DATE.xlsx の List)と完全一致で突合。SF側の表記(例:`株式会社ﾊﾞﾝﾀﾞｲ`)がListに無いと空欄。[[powerbi_client_name_mapping_gap_20260903]]と同型だが、従来の自動チェックはCAS実績(Raw YTD)側のみでSF側は対象外だった。
**対応(2026-12-10)**: Prep_SalesforceAllRecord.xlsxの見込対象案件のクライアント188件が未登録→187件をListに追記(14件は既存の調整後名に寄せ、他は法人格除去名)。`未登録取引先`のみ除外。バックアップ `~/CASExport/_backup_client_list/Client_Name_List_20261210_before.xlsx`。再計算後、E列空欄0を確認。Power BI側の更新(refresh)は本人作業。
**未解決**: SF側でクライアント自体が空欄の案件(PROJECT/TASK型中心)はマッピングでは直らない。再発防止はM側で未一致時に元のSFクライアント名へフォールバックする案を提示(採否は本人)。`client_name_mapping_check.py`のSF側拡張も候補。

## 自動化(2026-12-10追加、本人指示)
- `~/CASExport/client_name_mapping_check.py` に `check_and_update_sf()`/`--sf` を追加(Prep_SalesforceAllRecord.xlsxの見込対象案件の取引先をListと突合し、未登録を自動追記。既存名にNFKC一致ならそれ、なければ法人格除去名)。バックアップ `.bak_20261210`。
- `~/SalesforceExport/reports_pipeline/download_all_reports.py` の `run_combined_rebuild_sync()` 末尾から呼ぶ(SF案件リスト同期直後=SFレポートDL定時実行ごと)。追記があればTeams INFO、失敗はERROR。バックアップ `.bak_20261210`。
- Power BI更新は手動で1回実施(`~/PowerBIExport/pbix/refresh.py start`、aicon/Botブラウザ9226、約6分)。反映は次のPBI更新から。

## 訂正(同日): Salesforce名は「生の全角表記」で登録する
Prep_SalesforceAllRecord.xlsxのメインシートはASC()で半角化されており、最初に追記した187件は半角名だった。Power BIはSalesforce生の全角表記(`Ｔｏｙｏｔａ`/`株式会社`/全角スペース)で完全一致するため、1回目のPBI更新(10:48)後も141行中76行が空欄のまま。→ `_Original`シート(生)とメインシート(半角)を行で対にし、**生表記**でListに657件追記(調整後名は半角名の既存値→既存名一致→法人格除去の順)。`check_and_update_sf()`も生表記で突合するよう修正済み。教訓: 変換表との突合はPBIが見る生表記で検証する(DAX `executeQueries` で空欄行を直接数える: ~/PowerBIExport/pbix/refresh.py と同じトークン方式)。PBI手動更新は同日2回実施。

## 結果(12/10 11:02更新完了後、DAX確認)
CAS見込 141行中、クライアント名空欄は76→2行。残り2行はSalesforce側で取引先自体が空(マッピング対象外)。

## 追加(12/10 本人指示): 調整後名から法人格を広く除去
- 対象語: 一般社団/公益社団/一般財団/公益財団法人、独立行政法人、学校法人、合同会社、有限会社、有限公司(股分有限公司含む)、株式会社、(株)、㈱、Co.,Ltd./Inc./Corp./Corporation/Ltd./Limited/LLC/Pte.Ltd./S.A./B.V./Sdn Bhd 等。末尾の(○○作業)・(NPO等)は残す。「Company」は対象外。
- `~/CASExport/client_name_mapping_check.py` の `strip_corp_suffix()` を拡張(今後の自動追記も同じ規則)。バックアップ `.bak_20261210b`。
- ListシートE列(調整後)を全件更新(値249件+数式985件→値に置換。E列の `=SUBSTITUTE(ASC(A..))` 式は廃止)。調整後ユニーク名 1202→1091(同一社の表記ゆれが統合)。A列(元名)は不変。バックアップ `~/CASExport/_backup_client_list/Client_Name_List_20261210_before_suffix.xlsx`。
- Power BI更新を `refresh.py start` で開始(反映確認は未了なら次回)。PBI側に調整後名の固定フィルタがあれば要確認。
