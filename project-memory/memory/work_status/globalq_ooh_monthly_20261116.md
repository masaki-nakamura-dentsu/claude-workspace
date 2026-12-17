## [2026-11-16] OOH海外事例 月次引き継ぎ調査
Status: in_progress
- 過去手順確認→memory globalq_ooh_monthly_workflow。ライブラリ/ZUNO突合: 6〜10月漏れなし、List4も登録済み。
- 残: 8〜10月のViva(Global Q名義9232)/Teams GBC一般告知。文面案をユーザーに提示して承認待ち。DL済みpptx: scratchpad/dl/9473-9475.pptx
## [2026-11-16] 方針確定
Status: in_progress
- 10月まで告知不要、11月号以降を毎月Claudeが格納〜List4〜Viva(Global Q名義)まで実施。PAは使わない。Viva文面案を提示、承認待ち。自動化(定期チェック)の仕組みは未作成。
## [2026-11-16] 定期実行構築
Status: in_progress
- ~/GlobalQOOH/run.sh+prompt.md、launchd com.nakamura.globalqooh(毎日9:00、15日〜翌14日サイクル)をload済み。PA無効化はユーザーが実施済み。自動投稿OK(次回から)。残: Viva文面の承認、11月号公開後の初回実行確認。
## [2026-11-16] Viva文面承認
Status: done
- 文面承認済み。以後は定期実行(launchd)が自動投稿。初回は11/17 9:00、結果はTeams通知とログ~/GlobalQOOH/logs/202611.logで確認。
