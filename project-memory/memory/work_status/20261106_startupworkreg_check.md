---
name: 20261106-startupworkreg-check
description: 11/6朝の起動時自動化(Teams始業)が手動報告になった件の点検
metadata:
  type: project
---
Status: done
- 11/6 08:20起動。08:21 Teams「Chat」ボタンが40秒で見つからずERR(起動直後でTeams読込中の可能性)、08:22:04 NOCARD(カード未描画)、08:22:35 ALREADY(ユーザーの手動報告を検知)。自動化は止まっておらず再試行中だった(最大60分)。二重登録なし。
- 08:22時点のDRY実行(teams_start.js)は正常(ALREADY)。ボット9226のTeamsタブは「コミュニティとストーリーライン」画面で、サインイン/サインアウトのタブも残存。
- 未対応の改善案: 初回失敗時の待ちが約1分+NOCARDで遅い。起動直後のTeams読込待ちを短縮/事前ウォームアップ、通知(初回失敗時にWAIT)を検討。smtkin_stepは08:22に開始済み。

## 追記(11/6) Teams始業を廃止
run.shからTeams始業工程を削除(手動運用)。smtkinのみ自動。詳細 startupworkreg_teams_start_disabled。Status: done
