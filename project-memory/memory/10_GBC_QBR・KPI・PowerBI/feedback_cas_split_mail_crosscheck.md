---
name: feedback-cas-split-mail-crosscheck
description: 月次CAS取り込みでは利益スプリットを管理表だけでなく申請メール(Power Apps)と突合する。管理表xlsxは追従しない(11/5以降更新なし)ため、2026-12-02にUK/集英社が未反映になった
metadata:
  type: feedback
---
2026-12-02の11月分取り込みで、Dentsu UK(H10-2610051488、BD→BD/SP1各5.25M)と集英社(H10-2611009101)の利益スプリットが未反映のまま本番2ファイルに入った。原因は`GBC利益スプリット管理表.xlsx`(Requests)がPower Appsに追従せず更新されていなかったこと(最終更新11/5)。ユーザーから「今後も確実に反映されるよう手順/プログラムで抜けないように」と指示。

**Why**: スプリット漏れは部署別数字(BD/SP1等)が大きくズレる。合計は変わらないので気づきにくい。

**How to apply**:
- `~/CASExport/split_mail_sync.py` を `process_month` 冒頭で呼ぶ(実装済み)。Outlookエクスポートの【GBC利益スプリット新規/更新】メールを解析し、管理表に無い(受発注ヘッダNo+依頼月)を自動追記(bak_YYYYMMDD_auto作成)、Teams WARNで通知。
- 月次取り込み後の事後申請(確定後に届く)は自動では取り込み済み行に効かない。毎月の取り込み後と月次報告前に、メール突合で追記が出ていないか確認し、出ていれば個別に事後訂正(元行ゼロ化青字+移動先行追加、2ファイル)。
- 事後訂正の手順: 管理表追記→file2(final最新)を`CAS集計_old/<日付>_スプリット反映前/`へ退避→file1を`Archive - Data for Tableau/<日付>/`のバックアップで復元→`process_month('YYYY-MM')`再実行→`fix_and_recalc`→`pbi_source_check`→PBI更新。
- 依頼の元金額とCAS実績がズレる場合(UK: 申請10.5M vs CAS 10.436M)、元行は差額が残る(-64,000)。既存ロジックの仕様で、合計は保たれる。
関連: [[cas_csv_download_automation]]
