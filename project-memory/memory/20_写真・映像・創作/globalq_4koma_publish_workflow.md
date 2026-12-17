---
name: globalq_4koma_publish_workflow
description: Global Q 4コマ新話の公開〜告知の全手順(ページ公開・前話の次話ボタン・TOP追加・更新情報・ESQニュース・Teams GBC一般・Viva Engage)。次回は依頼がなくても最後まで進める
metadata:
  node_type: memory
  type: project
  originSessionId: f024a4be-302d-42b0-b865-d7dacba7bb57
  modified: 2026-11-19T23:45:48.910Z
---

ユーザー指示(2026-11-13): 「最新版で承認が降りたので公開して」と言われたら、以下を**全部**自動でやる。次回から都度聞かない。ブラウザ=会社Macは共有9226(esq365/Teams)。[[globalq_4koma_manga_project]] [[f_globalq_vivaengage_post_as_globalq]]

0a. **ユーザー指示(2026-11-20・恒常): ESQニュース(手順6)は投稿・登録ボタン直前で止める。ユーザーが最終確認して投稿する。[[f_globalq_esq_news_stop_before_post]]**
0. **ユーザー指示(2026-11-20): SharePointの公開・サイト修正(ページ公開/次話ボタン/TOP/List4)は自動で最後まで(ESQニュースは0aのとおり止める)。Teams・Viva Engageは投稿ボタン直前まで入力して止め、ユーザーが押す。確認はスクショでなくDOMテキストで([[feedback_minimize_screen_capture]])。**
1. 画像確認: SharePoint上の SiteAssets/SitePages/4koma_NNN/ の full/panel1 を SHA256でローカル最新版と照合。**画像サイズ**: 全体は幅770px(resizeDesiredWidth)、TOPの1コマ目は720px。そのまま入れると巨大になる(ユーザー注意)。
2. 新ページ(ID=サイトのページ内)を `POST /_api/sitepages/pages(ID)/publish`。
3. 前話ページ(4koma_{NNN-1})の zone4 section3(emptySection)に「前後記事用テキストボタン(GQ)」posi=2 を、前々話ページの同位置ボタンを複製して入れる(title=#NNN「題」, url=4koma_NNN.aspx)。
4. 4コマTOP(ID726)に#NNNブロック(画像WP+見出し+あらすじ、zone3)を最上段へ挿入し、以降のzoneIndexを+1。リスト項目MERGEでCanvasContent1を書き、`sitepages/pages(ID)/publish`(MERGE後はx.1の下書きになる)。
5. Global Q更新情報= Lists/List4「新着情報・ニュース」に1件: Title=4コマ漫画「題」が公開されました / field_1=公開日前日15:00Z / field_2=リンク付きHTML(809の型)。
6. ESQニュース= portalmain の `recentnewslist` に1件(自分の権限で作成可)。前話の項目(例28568)をコピーして Title/relatedlinks/contextparagraph2(リード)/mainvisual を差し替え、添付 `pre_visual_<yyyyMMddHHmmssSSS>_NNN題_ESQ.jpg`(1468x826、白地+黒太字タイトル+1コマ目)を AttachmentFiles/add、mainvisualにその添付URL。
7. Teams(**必須: ⓪件名欄を必ず入れる([[f_globalq_teams_post_needs_subject]]) ①URLはリンクにする=URL入力後に半角スペースを打つ(末尾が空白でないと自動リンクされない) ②画像を添付する=ファイルを添付>このデバイスからアップロードでESQバナー画像を1枚。2回付きやすいので1枚だけ残す。投稿後に表示確認**。2026-11-13にユーザーから指摘): GBCチーム「一般」チャネルへ「チャネルで投稿」、先頭に@GBC(チーム)メンション→空行→「Global Qで連載中の4コマ漫画…」→リード→■この漫画について→ページURL。※Teamsレール葉の data-fui-tree-item-value 末尾 `ChannelConversation|19:69612a9e85ef4a4f98f20c7f42a508ec@thread.skype` がGBC一般。
8. Viva Engage「こちらGlobal Q編集部」: **Global Q名義が必須**。専用ブラウザ=プロファイル `~/.chrome-profiles/globalq-bot`(ポート9232、2026-11-13作成・Global Qでログイン済み)。起動: `Google Chrome --remote-debugging-port=9232 --user-data-dir=~/.chrome-profiles/globalq-bot <コミュニティURL>`。ログイン切れならユーザーに頼む。投稿者名がGlobal Q(GQアイコン)か確認→「Share thoughts」→本文→URL+スペース→「Add images or videos」でバナー添付→Post。文面は「🌏️ 4コマ漫画「題」が公開されました 🌏️ Global Qで連載中の…+リード」。
スクリプトは前セッションのscratchpadにあったが消えるので、必要ならこの手順から再作成。Playwrightは最後に process.exit(0)。

**投稿の下準備スクリプト(2026-11-20作成・ユーザー指示「トークンを使わない手法を保存」)**: `.claude-sync/Scripts/globalq/post_prep.js`(+README_post_prep.md, config_example_ep16.json)。Teams(GBC一般)とViva(Global Q名義9232)を投稿ボタン直前まで入力し、DOMのJSONで検証(スクショ不使用)。次回7・8の投稿はこれを使う。通し実行は未検証なので初回は出力JSONを確認。[[feedback_minimize_screen_capture]]
**2026-11-20の教訓**: ①ESQニュースは前話項目(例28886)の全フィールド(category/newsdivision/infodivision/relationuser/consultant/descriptiondivision/contextparagraph1,3/creator)をコピーして作る。作成後に前話と全項目diffして空欄が無いか確認(newsdivisionが空だとポータルに出ない恐れ)。②post_prep.js teams は通し実行で成功済み(vivaは手作業で成功、スクリプト通しは未検証)。③9226が落ちたら上記コマンドで再起動し下書きは作り直し。④Global Q関連は9232が原則(List4/ESQは9226でも書けたが名義は本人)。
