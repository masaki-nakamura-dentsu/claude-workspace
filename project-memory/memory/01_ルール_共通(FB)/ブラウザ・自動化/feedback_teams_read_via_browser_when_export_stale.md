---
name: feedback-teams-read-via-browser-when-export-stale
description: Teamsの返信・最新投稿を確認するとき、ローカル書き出しに無ければ(古い/チャネル未収録)、本人に貼らせず共有ブラウザ(会社Mac9226)のTeamsを読んで取得する
metadata:
  type: feedback
---

Teamsの内容を確認するとき、`~/TeamsExport/data/teams_messages.jsonl` に目的の投稿が無い・古い場合は、**毎回**共有ブラウザ(会社Mac=9226、Teamsタブ)でTeams Webを開いて読み取る。本人に「貼ってください」と頼むのはブラウザでも読めなかった後。

**Why:** 2026-12-08、AIPP事務局(442チャネル)からの質問を確認する際、書き出しはチャネルの返信を拾っておらず(11/26で止まる)、私が本人に貼り付けを依頼したところ「書き出しが無ければブラウザから読むのは今回に限らず毎回」と指示された。[[teams_cli]] は送信・一覧のみで読み取り機能が無い。

**How to apply:** ①まずjsonlを検索 ②無ければ9226でTeamsを開き該当チャネル/チャットを読む(読み取りのみ、フォーカスを奪わず、開いたタブは閉じる。[[browser_account_routing]]) ③読めなければその旨と試した内容を伝えてから本人に依頼。

一般ルール: [[feedback_exhaust_access_routes_before_giving_up]]
