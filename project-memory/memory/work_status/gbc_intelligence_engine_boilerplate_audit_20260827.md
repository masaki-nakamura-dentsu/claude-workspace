# GBC Intelligence Engine — 「自己PR/CSR定型文」検出監査(BOILERPLATE vs SUBSTANTIVE)

## 2026-08-27T09:20:00+09:00 (会社Mac d14461)
Status: in progress
What: 中村さんから「わりと当たり前のことが知見として書いてあるものが多い、除外する
方法はないか」との新規指摘を受け着手。詳細な経緯・判定基準・試行錯誤は
[[gbc_intelligence_engine_project]]の2026-08-27後半セクション参照。

要点:
- LLM不要ヒューリスティック(country/client/industry空欄+数字なし)は精度五分五分で不採用
- 「GENERIC(一般常識) vs SPECIFIC(固有名詞・数値)」というv1のLLM分類軸は、中村さんの
  実際の100点満点採点(20件×2ラウンド)でGENERIC群80点・SPECIFIC群85点とほぼ差が無く
  不採用と判明
- 採点結果を分析し、実際の判断軸は「誰について語っているか」(自社の自己PR/CSR定型文 vs
  外部市場・消費者・事例についてのリサーチ知見)だと特定
- 新スクリプト`audit_boilerplate.py`を実装、qwen3:8bで28件検証しBOILERPLATE群68.0点・
  SUBSTANTIVE群80.8点(差13点、改善)。ただし個別の誤判定は残存
- `.claude-sync/claude_relay/windows_inbox.md`にtask-010として、300件本実行+
  qwen3.8:27bでのモデル比較検証をWindowsへ依頼(Status: waiting)
- 会社Macにもモデル統一のためqwen3.8:27bをpull中(バックグラウンド、~17GB)

Next: task-010の完了(Windows側)を待つ。完了後`boilerplate_audit_report.md`を確認し、
FULL DB(14,897件)へのこの軸の適用可否を中村さんと相談する。数値グラウンディング側の
未解決論点(解釈混入20%・月表記ズレ)も引き続き残課題。
