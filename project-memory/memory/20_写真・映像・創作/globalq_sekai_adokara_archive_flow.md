---
name: globalq_sekai_adokara_archive_flow
description: 「世界のアドから」Teamsチャネル投稿→Global Q(List1)自動格納のPower Automateフロー(globalq@所有)の仕様・再開経緯・注意(2026-12-14再開)
metadata:
  node_type: memory
  type: project
  originSessionId: 7ca1d0aa-e2fe-410d-bd60-91ce3f1d9e1c
  modified: 2026-12-14T06:14:01.924Z
---

ユーザー指示(2026-12-14): 世界のアドから(マーケ統括センター・メディアイノベーション研究部、長谷川さん発行)が11/19に再開したので、Global Qへの自動格納を再開し、GlobalQサイトの「マーケット情報/ツール>一般」に入口ページを復活する。関連 [[globalq_ooh_monthly_workflow]] [[power_automate_gotchas]] [[f_globalq_vivaengage_post_as_globalq]]

**元**: Teams「世界のアドから」チーム(groupId f45b4707-787e-4f4b-8955-5c849b83cc06)の「「世界のアドから」本編」チャネル(19:d47e2430acc24361a43e55f76c23a057@thread.tacv2)。発行者は北村映子さん名義。再開後は**件名なし**・本文先頭のH1(または初回告知はH2)が題名。形式「海外広告・マーケティング業界ニュース｜2026年12月10日（木）」でほぼ毎営業日。Vol.番号は廃止。
**格納先**: SharePoint globalonedentsu のリスト「世界のアドから」=`/Lists/List1`(Id 00339ebd-90b7-41e7-b51b-9a18c103f42d)。列=Title / 本文(Note・プレーンテキスト) / 添付。既定ビュー「世界のアドから_最新」=Created降順・1件表示。
**フロー**: globalq@(環境Default-fccbe2bf…)の「世界のアドからTeamsをGlobal Qのリストへ追加」id 89a7a331-bfff-4e56-b8cc-4cedc3b34ef5。トリガー=チャネルに新しいメッセージ(1分ポーリング)。2026-08-06に「トリガー無し(NeverTriggeringDetected)」で自動停止していた→2026-12-14に再定義して開始。
- 2026-12-14の修正: ①件名が空なら本文先頭行をTitleに(250字上限) ②見出しタグ(h1-h4)をpに置換してからHtmlToText(変換器が見出しを**大文字化**するため) ③不要な「すべてのリストとライブラリを取得」を削除。旧定義バックアップ=scratchpad main_def_backup_20261214.json(消えていたら再取得不可)。
- 標準コネクタのみ(Teams/SharePoint/Content Conversion)。**globalq@にPremiumライセンスは無い**: Request/Responseトリガー等を使うと `Suspended: BillingConsumption` になる(検証用の一時フローで実際に発生)。
- 2026-12-14に11/19〜12/10の15件(List1 Id 1315〜1329)を一時フローで追い格納(12/9 8:06の初回版は8:09の再投稿があるため除外)。
**Flow API検証のコツ**: ボタントリガーはAPIから入力が渡せない→検証したいHTMLをフロー内のComposeに文字列リテラルで直書きして実行。式(@…)内に長文を入れると8192字上限に当たる。run履歴の入出力は outputsLink のURLを日本語部分を%エンコードしてcurlで取得。
**Viva Engage告知**: 2026-12-14にユーザー指示でフロー末尾に「Viva_Engageに投稿」を追加(Yammerコネクタ標準、Global Q名義=globalq@接続、group_id 67008929792、title+固定文+入口ページURL、画像なし)。List1格納成功後に実行。初回の実投稿での確認は12/15以降。

**入口ページ(2026-12-14完了)**: `SitePages/info_tool_sekai_adokara.aspx`(新規)+ Global_info_tools「一般」にカード追加。ページはList1の既定ビュー(最新1件)と「過去の配信一覧」ビューを表示。作り方=骨格ページをcopyToして CanvasContent1 をMERGE→Publish(Global Q名義9232、SP REST)。canvas文字列は `&#123;`等でエスケープされた形式なので正規表現置換時は style="text-align&#58;center;" 等に注意(見出し置換失敗の実例あり)。Flow API用トークンは `get_flow_token.js` のポートを9232にして取得。
