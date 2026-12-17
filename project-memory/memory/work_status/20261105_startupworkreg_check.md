---
name: 20261105-startupworkreg-check
description: 11/5朝の起動時自動化(勤務開始報告+smtkin)の点検結果
metadata:
  type: project
---
Status: done
- 11/5 08:24起動。run.shは動作(9226起動・location=home判定OK・ifconfig/通知のLANG問題は10/27以降解消、launchd_err.logの新規エラーなし)。
- Teams始業は失敗: ボット用9226のTeams「1-1. 出退勤報告用」に**11/5の本日カード(Workflows 06:00投稿)が存在しない**(リロードでも最新は11/4カード)。NOCARD_TODAYでリトライ継続(~09:25まで)。原因候補=Workflows(Power Automate)の本日投稿が未実行、またはユーザー本人のTeams画面にだけある。
- teams_start.jsはDONE判定で二重押下しない(ALREADY)。リトライ終了後にsmtkin_step.shが走る。

## 追記(09:10)
- 失敗: ボット用Teamsのサイトデータを消して再サインインしたところ、本日カードが見えるようになり、09:07に`teams_start.js`が始業ボタンを押した(UNVERIFIED)。ユーザーは既にカードで手動始業済みだったため**二重登録**。ユーザーが手動で削除する。
- 原因: 手動始業の返信は「Open N replies」で畳まれ、`DONE`判定(本文に「中村 HH:MM 始業」)で検出できない。カードが見えた瞬間に押す設計の穴。
- 対策案: 押す前にスレッドを展開して自分の始業を確認する/本人の手動報告を検知できないうちはキャッシュ操作をしない。
- 今朝の根因: ボット側Teamsが11/5カードを取り込めていなかった(キャッシュ削除+再サインインで解消)。

## 追記(09:25) 修正完了
- teams_start.js: 押す前に「N 件の返信を開く / Open N replies」を展開して本人の始業を確認(ALREADY(thread))。DRY=1でボタンを押さずに検証可。UIは日本語表示なので正規表現は両言語対応。バックアップ `.bak_20261105b`。
- テスト(DRY): 11/5カードで「ALREADY(thread)」を確認。重複分はユーザーが削除済み。
