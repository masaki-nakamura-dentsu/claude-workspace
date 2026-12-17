---
name: tableau-vs-pbi-cas-check-20261104
description: 2026-11-04 Tableau書き出し(1.CAS実績/2.CAS見込)とPower BIの照合結果
metadata:
  type: project
---
Status: done(照合のみ。Tableau修正は未)
- 方法: Downloads内pptxの画像を目視、PBI側は `~/PowerBIExport/pbix/q.py <dax>`(executeQueries, port9226)で Raw YTD / CAS見込 を照会。
- 一致: 四半期・年別CAS売総(2026 Q1-Q4=88.0/109.4/105.3/34.9M)、Q3クライアント別、見込A/B/C合計(34.38/32.17/23.446M)。
- Tableau側の不具合: 案件一覧の部署/地域/市場/事業区分が全行NULL(PBIは値あり=Crosstable結合ずれ)、スライド6(CL別FEE)がQ2データ混在(レノボ7.5M=Q2)、スライド7空白、見込の凍結ラベル"FALSE"、クライアント名NULL(PBI側も調整後名が欠損多数)。
- 関連 [[qbr-crosstable-monthly-update-process]]

## 追記(Tableauファイル解析)
- 原因確定: `QBR作成/Prep_SalesforceAllRecord.xlsx`(11/4 10:41保存)が openpyxl保存で数式131,400セルとも値キャッシュなし → Tableauが部署/地域/市場/事業区分を全NULLで読む。Raw YTD→Crosstable→SF案件リストの突合は302行全件「SF案件リストに無い」判定。
- 再発源: `~/CASExport/sync_sf_record_list.py` が保存後に `_xlsx_recalc_fix.fix_and_recalc` を呼んでいない(要修正)。`pbi_source_check.py` のWATCH_FILESにも未登録。
- 対処(未実施・auto modeが共有OneDriveファイルの変更を拒否): fix_and_recalc を当該ファイルに実行→Tableauでデータ更新→再エクスポート。バックアップはscratchpadにcp済みではない(拒否で未実行)。
- 他に値なし数式あり: GBC CAS実績_FY22(7,914)・Pitch-List(3,168)・Crosstable(30) — 空文字返却の可能性、要確認。
- Status: open

## 追記2(15:32 対処実施)
- Prep_SalesforceAllRecord.xlsx に fix_and_recalc 実行成功(2.6MB→4.5MB、キャッシュ値復元を確認)。バックアップ: scratchpad/Prep_SalesforceAllRecord_before_recalc_20261104.xlsx
- `~/CASExport/sync_sf_record_list.py` に save_safely 後の fix_and_recalc 呼び出しを追加(失敗時は警告)。
- 未実施: pbi_source_check.py の WATCH_FILES 追加、Tableauでデータ更新→再エクスポート、他ファイル(CAS実績_FY22等)の値なし数式確認。
- Status: open
- 追記3: pbi_source_check.py の WATCH_FILES に Prep_SalesforceAllRecord.xlsx を追加(bak_20261104あり)。

## 追記4(値なし数式の確認+再エクスポート1.QBR_CAS実績 V1.0.pptx 確認)
- 値なし数式の正体: Excel再計算済みで「キャッシュ値なし」は0件。残るのは数式が""を返すセル(CAS実績Raw YTD 7,914/Crosstable Check 1,906/Pitch-List Formatted 3,168)で正常。
- 実害ありの#REF!: Crosstable J列(見出しなし)に `=COUNTIF(#REF!,C…)` が40セル(J1431,J1432,J1433,J1469…J1694)。CAS実績の実績BD(Pivot)-売上総利益シートB22にも#REF!1件。未修正(共有ファイルのため要確認)。
- 再エクスポートpptx: スライド9の四半期合計は Raw YTD と一致(2026 Q1-Q4=88.0/109.4/105.3/34.9M)。スライド6のCL別FEEは、レノボ7.5MがRaw YTDではQ2(6月・オンラインメディアプランニング)のみ→まだQ2混在の疑い。部署/地域列の復旧はスライドに出ないため未確認。
- Status: open

## 追記5
- Crosstable J列の#REF!40セルをExcel(AppleScript clear contents)で削除・保存済み(0件確認)。バックアップ: scratchpad/Crosstable_before_Jcol_20261104.xlsx。CAS実績_FY22のB22 #REF!(実績BD Pivot売総シート)は未対応。
- スライド6 Q2混在の原因確定: `1. QBR_CAS実績 V1.0.twb` のワークシート `Fee # (Q)`(当四半期CL別FEE金額)と `Fee G (Q)` の四半期フィルタ(filter-group='8', [qr:DATEVALUE:ok])が member='2'(Q2)。他の(Q)シート(ABCDX/Action Cat/Actual List/Overall #)は '3'。→3に直す(未実施・ユーザー指示は調査のみ)。
- Status: open

## 追記6
- `1. QBR_CAS実績 V1.0.twb` の Fee # (Q)/Fee G (Q) の四半期フィルタ 2→3 に修正(XML検証OK)。バックアップ: scratchpad/twb_bak/ に1〜8全て。他7ファイルの四半期/年フィルタを走査し、同種の固定ミスは無し(2,5は全四半期、3,6,7,8は四半期フィルタなし)。
- 要確認: 1.の All CL (Q+P)/D13 CL (Q+P)/New CL (Q) は「Q1除外」のhideフィルタ(4.は'3'のみ)。5.貢献見込は年2024-2026含む(2.は2026のみ)。未修正。
- Tableau Desktopが起動中: 開いていたら保存し直さず再読込が必要。
- Status: open

## 追記7(再エクスポート 15:51版)
- スライド6: Q2混在解消(レノボ消え、BAT 9,225,000/サントリー8,000,000/ARCHION5,000,000/日立建機4,800,000がRaw YTD Q3と一致、合計54,240,302)。
- スライド4(D13 CL (Q+P)): 「当四半期」なのにQ2/Q3/Q4が並ぶ(Q1除外フィルタ)。要判断。
- Status: open

## 追記8
- スライド4(D13 CL (Q+P))の「当四半期」表示は、ユーザーが手作業でQ3のみに修正(判断: 見出し通りQ3だけ)。All CL (Q+P)/New CL (Q) の同様フィルタは未確認(ユーザーの手修正範囲は未聞き取り)。
- 残: CAS実績_FY22のB22 #REF!、5.貢献見込の年2024-2026、修正後の再エクスポート確認。
- Status: open

## 追記9(15:55版pptx)
- スライド2(CAS売総/クライアント数 2026=105M/51社)・3(All CL Q3のみ)・5(New CL Q3のみ)・6は問題なし。スライド4(D13)は依然Q2/Q3/Q4表示。twb(15:54保存)のD13 CL (Q+P)にも「Q1除外」フィルタが残る=手修正は未反映/未保存の可能性。
- Status: open

## 追記10(16:00前後の全8デッキ再エクスポート確認)
- 1.(スライド4のみ再出力): D13がQ3のみに修正済み。ただし前年同期比が全クライアントで売総と同額(例 資生堂 4,298,335/4,298,335)→前年同期のQ3(2025)が計算に入っておらず誤りの疑い(修正前は 資生堂 -4,659,477)。Q1除外フィルタが前期差(-4)テーブル計算の参照期間を残す役割だった可能性。要対処。
- 2. CAS見込: 確度別構成の凍結ラベル"FALSE"・上位案件のクライアント名NULLが残存。
- 3. CAS実績+見込 / 4. 貢献実績 / 5. 貢献見込 / 7. ピッチ状況: 四半期・年の不整合なし(4.の上位にNULL名あり)。
- 6. 貢献実績+見込: 月次チャートが2025/01-12(2025年データ)で、見込A/B/Cと示達予算が0表示(2,563Mの予算線は有)。2026に切り替わっていない疑い。要調査。
- 8. CAS実績_見込比較: 「2026案件ランキング(1~8実績+9月以降見込)」等のラベルが古い(現在は10月まで実績)。
- Status: open

## 追記11(16:25 スライド4前年同期比)
- 原因: D13 CL (Q+P)は四半期フィルタQ3のみ(ユーザー手修正)なので列が2025Q3/2026Q3の2列になり、表計算 LOOKUP(...,-4) が参照先なし→前年=0で売総と同額。
- 修正: 1.twbの「前期差（-4）」計算(2箇所)を LOOKUP -1 に変更(2025は post-calc hideで非表示のまま)。バックアップ twb_bak/1. QBR_CAS実績 V1.0_before_lookup_20261104_1620.twb。Tableau側で再読込→再エクスポート確認待ち。
- 6.貢献実績+見込 / 8.は未着手(ユーザーが手修正済みのpptxあり)。
- Status: open

## 追記12(16:30 ユーザー手修正後の6・8確認)
- 6.貢献実績+見込(16:18): 月次が2026/01-12に切替済、見込A/B/C(365.8/193.3/88.2M)・達成度(79.5/87.1/90.5%)が3枚で整合。問題なし。
- 8.CAS実績_見込比較(16:16): タイトル「1〜10実績+11月以降見込」に更新済。タイトル末尾に「_」が残る(軽微)。
- 1.スライド4: twbのLOOKUP -4→-1修正済、Tableau再読込→再エクスポート確認待ち。
- Status: open
