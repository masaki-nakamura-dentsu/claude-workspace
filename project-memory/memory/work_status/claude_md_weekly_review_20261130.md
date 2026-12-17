# CLAUDE.md週次レビュー 2026-11-30
Status: done
- 対象: 2026-11-22T23:50:45Z以降のセッション(ユーザー発話約260件)。
- 追記: なし。
  - Adobe強制終了(65755343、11/28)は `feedback_never_force_quit_adobe` で記録済み。
  - 旧版フォルダの指示違反(cc5f27d5、11/25)は `feedback_latest_single_file_old_folder_online_only` で記録済み。
  - ブラウザの使い分け(466a13ff、11/28)は既存ルールあり。
  - 見積/請求後のfreee対応(e0925d24、11/26)、動画手法の選び方(6ce23362、11/29)はメモリ記録済み。
- 圧縮: CLAUDE.md 10720→8163バイト。Difyの利用ルール原文は `dify_llm_backend` 末尾、圧縮前の全文は `global_claude_md_full_history` 末尾へ追記。
- バックアップ: `Scripts/MemoryWeeklyReview/claude_md_backups/20261130/CLAUDE.md`
- 未対応: CLAUDE.mdが参照する memory `teams_webhook` のファイル(teams_webhook.md)が見つからない。リンク先の確認が必要。

## 会社Mac(d14461)分の追記 2026-11-30
Status: done
- 対象: 会社Macの2026-11-22T23:50:45Z以降のセッション(対話51件・発話152件。単発の長文指示は自動ジョブとして除外)。
- 追記: なし。CLAUDE.mdは8163バイトで追加圧縮もなし。
  - ブラウザの保存パスワード消失・接続切れ(4bb9a1ad 11/27、8b55fff4 11/29)は `feedback_keep_browser_login_stable` で記録済み。
  - 「文体・書き方を学んで」(5be33db8 11/26、2b6683c7 11/26、473fbd4b 11/27)は既存の記録ルールと文体memoryの範囲。
- 要確認: マーカー `claude_md_review_marker.txt` はDropbox共有。片方のMacが先に更新すると、もう片方の未確認セッションが対象から漏れる(今回は実行中に 2026-11-29T23:32:54Z へ更新された。当方は更新前の値を読んだので漏れなし)。マシン別マーカーへの分割を提案。
- `teams_webhook` のリンク切れ: 近い名前は `40_Claude環境・連携基盤/teams_webhook_powerautomate.md`(リンク先は未修正)。
