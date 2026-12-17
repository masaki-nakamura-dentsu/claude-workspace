# GBC Intelligence Engine — FULL DB本実行(PoC判断、2本同時開始)

## 2026-08-27T09:55:00+09:00 (会社Mac d14461)
Status: in progress
What: 中村さんが「まずは今のクオリティでPoC進めたいので、Fullをスタートしても良い」と
判断。数値グラウンディング(解釈混入20%・月表記ズレ)・BOILERPLATE軸(分離幅14.2点)の
未解決論点はあるが、これ以上の精度改善を待たずPoCとして本実行を開始した。
詳細は[[gbc_intelligence_engine_project]]の2026-08-27後半セクション参照。

開始した2本:
1. Stage A/B新パイプライン本実行(`full_pipeline_v2.py`新規作成) →
   task-011としてWindowsへ依頼(windows_inbox.md、Status: waiting)。
   qwen3.8:27b、SSD接続、14,597件、約79時間見込み
2. BOILERPLATE軸全件分類(`full_boilerplate_audit.py`新規作成) →
   会社Mac(d14461)でバックグラウンド実行中(PID 10069)。qwen3:8b使用
   (27bはこのMacで1件120秒超と非現実的に遅く不採用)、14,597件、約40時間見込み。
   500件刻み+30分無進捗スタール検知のMonitorで監視中

両方とも既存本番DB・既存Agency OS Packは無変更、出力は新規ファイルのみ
(`output_v2/full_v2_results.jsonl` / `output_v2/full_boilerplate_audit_results.jsonl`)。

Next: 両方の完了を待つ(数日規模)。完了後、(1)migrate_v2_schema.pyの本番適用、
(2)BOILERPLATE軸の扱い方(除外 vs 優先度低下、`full_db_migration_design.md`7-4節の
オープンな論点)を中村さんと相談してから本番DBへ反映する。

## 2026-08-27T10:10:00+09:00 (会社Mac d14461)
Status: done
What: 中村さんの指示で「FULLはWindows側で実行する」方針に統一。会社Mac側の
`full_boilerplate_audit.py`(PID 10069、37件処理済み)と監視Monitorを停止。37件は
シードデータとして残置。BOILERPLATE軸のFULL監査をtask-012としてWindowsへ依頼
(windows_inbox.md、Status: waiting)、task-011(Stage A/B FULL)と同時並行実行の
方針(GPU競合時はtask-011優先、qwen3:8b使用で負荷軽減)。
Next: task-011・task-012両方の完了(またはtask-012の一時停止判断)を待つ。
