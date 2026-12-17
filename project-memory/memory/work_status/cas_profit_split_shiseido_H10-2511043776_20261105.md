---
Status: done
Date: 2026-11-05
---

# 利益スプリット反映: H10-2511043776 (株)資生堂(ホールディングス作業) 2026 Q2 Global Media Central Fee 10月分

## 依頼
2026-11-04 19:02 小川GMがTeams「FY26 Q3」チャネルで投稿(山本高・中村・金井宛): AP2部に10月で入っている資生堂(HD作業) 19,255 はグローバルメディアAOR作業に伴うAP3部の数字。確認・更新の相談。山本高さんは19:03に「修正致します」と返信済み。中村さんの指示: AP2→AP3、利益スプリットと同じ対応。

## 実施(AP2 -19,255 → AP3)
- file1 `QBR作成/GBC CAS実績_FY22 TO DATE.xlsx` Raw YTD: 6215行(AP2)売総利益→0・青字、6293行にAP3 売上0/原価0/売総-19,255 青字を追加。
- file2 `CAS集計/CAS集計 FY26_GBC_クライアント_件名別_final20261105.xlsx`(final20261104から新規): 1329行→0、1407行にAP3追加。
- 10月売総合計は前後とも34,899,024。バックアップ: Archive - Data for Tableau/20261105/。

## 注意(失敗と教訓)
- OneDrive上のfile1をopenpyxlで直接保存したらタイムアウトでファイルが途中で切れ(548KB)、Archiveのバックアップから復元(バイト一致確認)。以後は**ローカルの作業コピーで編集・fix_and_recalc→完成品をOneDriveへcp**。
- `python3 -I` だとvenvのpandasが見えない。パイプラインは/Library/Frameworks/Python.framework/Versions/3.14/bin/python3で実行。
- 山本さんが別途修正する可能性(Rev YTD-Pivot等)→二重修正に注意。[[cas_profit_split_H10-2601045674_20260907]]

## 追加対応(同日)
- GBC利益スプリット管理表.xlsx(アレココ/設定関連)のRequests表17行目に登録(10月、AP2部→AP3部、-19,255、登録者Masaki Nakamura、ステータス新規)。openpyxl保存だとcustomXml/表定義が落ちてPower Appsが壊れる恐れがあるため、**zip内のsheet1.xml/table1.xmlを直接パッチ**(inlineStrで1行追加、table ref A1:S17)。read_split_requestsで認識確認済み。原本はscratchpad/w2/orig.xlsxに退避。
- Power BI: pbi_source_check.pyでOK→ワークスペースGBC数字管理レポートのセマンティックモデルを「今すぐ更新」、2026/11/5 9:25:32完了。「アプリを更新」(アプリ公開)は未実施。

## 追加対応2(同日 9:40頃)
- ユーザー指摘: SharePoint上の管理表(GBCarekoko)に未反映。原因: ローカル同期フォルダ(OneDrive-電通/GBC_アレココ…)へXMLパッチしたファイルが約15分たってもSharePointへアップロードされなかった(OneDrive同期が滞留)。
- 対応: ローカルは原本に戻し(競合回避)、**Excel Online(9226)で17行目を直接入力**。入力値: 依頼日2026/11/5, 10月, H10-2511043776, 資生堂HD, AP2部 -19,255 → AP3部 -19,255, 新規, 備考, Masaki Nakamura, GUID。A列(ID)は非表示列で空。
- Excel Online自動入力の教訓: iframe(jpc-excel…xlviewerint)内のNameBoxで移動→page.keyboard.type。insert_text/貼り付けは効かない。日本語セルは先頭の文字が落ちることがあり、'x'+文字で入力→F2→Home→Deleteで除去すると確実。入力後は必ずNameBox+数式バーで読み戻す。
- 未解決: ローカル同期コピーが古いまま(16行)。パイプライン(月次、次回12/2)はローカルを読むので、同期が戻るまで17行目は読まれない。10月分CAS実績自体は反映済みなので当面影響なし。
