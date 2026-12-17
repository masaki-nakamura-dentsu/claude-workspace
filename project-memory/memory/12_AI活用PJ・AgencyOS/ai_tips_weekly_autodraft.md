---
name: ai_tips_weekly_autodraft
description: 毎週月曜のアンバサダー向けAI Tips投稿を、セッション開始時に自動で送信直前まで準備する仕組み(フック+スクリプト)
metadata:
  type: project
---

2026-12-08、12/7週の配信を忘れたことを受け、ユーザー指示で構築。pending_remindersの一言リマインドは一度も発動しなかったため、**SessionStartフック**(`~/.claude/settings.json`→`.claude-sync/Scripts/weekly_tips/session_hook.py`)に変更した。

- 月〜金のセッション開始時、その週が未投稿ならClaudeに `prep.py` 実行を指示。Claudeは依頼より先に実行し、「下書き完了、送信してください」と伝える。
- 中身: その週のスライドだけのpptx(動画付き、セクション削除)+その週のデモ素材zip+文面を、会社Mac 9226のTeams「GBC AI業務活用PJ 共有会」の入力欄に添付付きで入れる。**送信は本人**(「送って」で `send.js`)。
- 予定は `schedule.json`(12/14週=Tips8、12/21週=Tips10まで登録済み)。新月分の資料ができたら追記。1月分が無い週はフックが「予定なし」と知らせる。
- 送信済み確認は state.json の posted(Teams exportでも自動判定)。

**Why:** 本人は毎日セッションを開くので、ここに仕掛けるのが確実。受け手視点で、その週の分だけ添付するのが親切(本人指示)。
**How to apply:** フックの指示が出たら最初に実行。送信後に本人から確認が取れたら posted に追加。関連 [[f_ambassador_teams_post_style]] [[ai_katsuyo_pj_weekly_tips]]
