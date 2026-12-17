---
name: feedback_outlook_check_web_when_not_in_export
description: 最近届いたメールがローカルOutlookエクスポートに無いときは、`outlook list/read`(Outlook Web, 会社Macは9226)で直接確認する。返信下書きに頼んでいない約束文を足さない
metadata:
  type: feedback
---

**ルール(2026-12-08 ユーザー指示)**: メールの内容を確認するとき、`~/OutlookExport/parsed_emails.jsonl` に見当たらなければ、「ない」で止めず Outlook の中身を直接見る。ローカルのOutlookフォルダに入れないときは、ブラウザ操作の Outlook Web(`outlook list "<語>"` / `outlook read <n> --search "<語>"`、会社Macはport 9226)で読む。

**Why:** エクスポートは遅れる(届いたばかりのメールは入っていない)。見当たらないまま推測で下書きを書くと、実物の件名・宛先とずれる。

**How to apply:** `outlook list` の検索語は件名の語＋差出人名が当たりやすい。下書き[下書き]行が混ざるので、差出人が相手のものを選ぶ。関連 [[outlook_cli]] [[local_work_data_export]] [[browser_account_routing]]。

**併記(同日の指摘)**: 返信の下書きに、頼まれていない約束・確認の一文(例「念のため〜確認しておきます」)を足さない。依頼された内容だけを簡潔に書く。

一般ルール: [[feedback_exhaust_access_routes_before_giving_up]]
