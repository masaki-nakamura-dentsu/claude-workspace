---
name: overseas_office_ms365_crm_design
description: 海外拠点の業務把握用「Salesforce相当」をMS365(SharePoint/Power Automate/Power BI/Power Apps)で作る設計方針。採用案・前提・未確認事項(2026-11-11検討開始)
metadata:
  node_type: memory
  type: project
  originSessionId: bce691e8-4c35-4a13-b231-43ee8350b48a
  modified: 2026-11-11T01:36:20.346Z
---

2026-11-11、戦略企画部の目標1「海外事業の意思決定基盤」・目標3「案件管理→戦略実行管理」・目標4「各国ケイパビリティ集約」に関連して、海外拠点の業務内容を把握する仕組みをMicrosoft系だけで作る検討を開始([[gbc_department_move_2026]])。

## 設計方針(チャットで提示済み・本人の承認はまだ)
- **推奨=案A**: SharePointリスト(データ)+Power Apps(入力)+Power Automate(承認・通知・月次スナップショット)+Power BI(可視化)。M365付帯の標準コネクタ内で完結させる。案B=Dataverse(SFに最も近いがPremium要)、案C=Excel+Forms(最軽量だが拡張不可)。
- **GBC案件と同型のスキーマ**にする: 案件(親)+月別見込(子)、フェーズ=New/In Progress/Won/Incomplete、商流=In-Out/Out-In/Out-Out、確度A/B/C、事業区分。Power BIでSF(日本)と海外を縦結合でき、将来SFへ移すときも既存の[[gbc_salesforce_pitch_import_csv_automation]]の型で取り込める。
- 案件IDは案件名でなく「国コード+年月+連番」の自動採番(SF外部ID30字超過の実例あり)。クライアントは自由記入でなくクライアントマスタ(SFのAccountマッピング約1060件が種)へのlookup+新規は申請フロー。
- データソースは**Excelでなくリスト**(利益スプリットアプリでExcelデータソース破損・月またぎ上書きの前例: [[profit_split_app_datasource_reconnect_20260914]] [[profit_split_app_headerno_month_collision_bug]])。
- Flow/アプリは個人所有にしない(共有アカウント+共同所有)。[[power_automate_gotchas]]を参照。

## ライセンス前提(2026-11-11 WebSearch、1次ソース未確認の部分あり)
- M365付帯のPower Apps/Power Automateは標準コネクタのみ。HTTP・カスタムコネクタ・Dataverse本体はPremium。Premiumのフローを呼ぶアプリは利用者にPremium権が必要。
- Dataverse for Teamsは廃止方向(新規環境作成停止が2026-11-15頃との情報。要1次ソース確認)。土台にしない。
- SharePointリスト: 3,000万件/ビューしきい値5,000(インデックス列で回避)。Power Appsの委任上限にも注意。

## 未確認(これが設計を分ける)
1. 拠点が同一テナントか別テナントか(別ならゲスト招待・ゲストのPower Apps利用可否)。最大の不確定要素。
2. 拠点数・利用者数、見たい問い3〜5個、既に拠点が出しているExcel/週報の有無。
3. Power Apps Premium/Dataverseの利用可否(make.powerapps.comでDataverseテーブル作成可否・フローのPremium表示で確認)。
4. 取引先担当者の個人情報の越境移転(GDPR/PDPA/PIPL)。MVPは会社単位のみ保持が安全。

## 次の一手
回答を得て設計書化 or MVPのリスト定義作成。**共有SharePointへの新規サイト/リスト作成・ゲスト招待・有料ライセンス購入は着手前に本人確認**([[feedback_sharepoint_permission_confirmation]]相当のグローバルルール)。

## 2026-11-11 本人の決定事項(実装前の合意)
- システム名/サイト名=**DentsuCRM_GBC**(SharePointサイトを新規作成)。運用アカウント=**aicon共有アカウント**(サイト・リスト・Power Apps・フローの所有者。個人所有にしない)。
- **JCI報告と同じ入力項目を1案件に持たせる**(二重入力を避ける)。案件(親)の項目はBD部シートの列(build_import_csv.pyのRAW_COL: フェーズ/案件名/担当駐在員名/クライアント/地域/市場/ピッチ種別/ピッチ実施日/結果判明日/外貨/ピッチスコープ/ブランド名/提供サービス/契約期間/リードエージェンシー/競合/獲得/GBCサポート/BPサポート/勝因敗因/JPターンアラウンド/部署/責任者/活動項目/商流/事業区分 ほか)をそのまま採用。
- **売上・利益は発生月ごと**に月別見込(子)へ複数行で記録(案件ID+年月+確度+通貨+売上+売総/利益)。JCIの「外貨Group売総」は売総側に対応させる想定(要確認)。従来JCIの年度/月は結果判明日の年月で代用していたが、新方式は実際の発生月。
- 月次JCI提出は、リストから「日系ピッチ案件リスト」形式のExcelを書き出し→既存build_import_csv.pyでSF取込、の流れで一本化する案。
- 実装手段の案: aicon登録済みブラウザでSharePoint REST(同一オリジンfetch)によりリスト/列を作成(GUIクリック不要)。着手前に本人許可を取る。サイト作成権限がaiconにあるか要確認。

## 作業フォルダ(2026-11-11 本人指示: メモ・データはここに集約)
`Work/GBC_戦略企画部/GBC_業管&経理関連/DentsuCRM_GBC/`(README.md / scripts/ / メモ/)。今後の作業メモ・データ・スクリプトは全てここへ。
- aicon用ブラウザ=会社Mac 9228(`~/.chrome-profiles/aicon-bot`)。SPセッションはChrome終了で消える→再ログイン(MFA)は本人。トークン抜き出しはauto modeで拒否される→Cookie+X-RequestDigestの同一オリジンRESTのみ使う。
- 通貨: 外貨・円貨とも入力可、円換算は計算列(通貨=JPYなら入力値、他は×為替レート)。
- 2026-11-11 実装: サイトDentsuCRM_GBC作成済み(所有者aiconのみ。中村追加は許可待ち)、6リスト作成済み。詳細は作業フォルダのREADME。
