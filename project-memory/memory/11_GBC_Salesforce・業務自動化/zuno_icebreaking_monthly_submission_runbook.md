---
name: zuno_icebreaking_monthly_submission_runbook
description: 毎月のGLOBAL ICE-BREAKING NEWSをZUNOナレッジ提供フォームへ提出する手順(依頼受領〜送信〜記録)。月初に佐藤文さんから依頼が来る
metadata:
  node_type: memory
  type: project
  originSessionId: 7c143007-9729-4a6e-8999-14b09546c671
  modified: 2026-12-02T23:36:30.954Z
---

**毎月の定例**: 月初(11月は6日、12月は2日)に佐藤文さんから「今月もZUNOチーム共有を」とメールが来る(Dropbox共有リンクのZUNO用pptx)。ユーザーは「提出お願い」と言うだけ。ナレッジID 7987、代表 杉山拓哉・メンバー 佐藤文。履歴は [[zuno_knowledge_form_monthly_icebreaking]]。

**手順**
1. ファイルは `Work共有作業系/戦略企画部/Global Q/4_格納コンテンツ関連情報/31_ニュースレター…/GLOBAL ICE-BREAKING NEWS/Global_Ice-Breaking_News_YYYYMM_ZUNO.pptx` に同期済み。0バイトなら `open -g` でDL(PowerPointが開くので最後に保存せず閉じる)。
2. 提出フォルダ `Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/02_ナレッジ共有/全社ナレッジシェア推進(ZUNO)/YYYYMMDD提出_GLOBAL-ICE-BREAKING-NEWS_YYYYMM/` へ `Global_Ice-Breaking_News_YYYYMM.pptx` でコピー。`soffice --headless --convert-to pdf`(~/.local/bin)でPDF作成し、ページ数がpptxと一致するか確認。
3. 会社Mac共有ブラウザ(d.co.jp 9226)でフォームを開く。URL: https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=v-LL_N6IxEmvkh6VAMsppO5esHls1KhDsvlsBnTQjnZUM0hERlVRV0s1VTlGT0RESVhVWjBVNlZIUSQlQCN0PWcu (アカウント選択画面が出たら会社アカウントをクリック)。playwright は `/Users/d14461/sharepoint-capture/node_modules/playwright` を connectOverCDP で使う。
4. 入力: Q1 pptx+pdf添付 / Q2 ①dJ開示対象 / Q3 確認しました(radio) / Q4 都度用途の承認が必要 / Q5 ②掲載済案件の資料更新/追加 / Q6 追加（先頭） / Q7 GLOBAL ICE-BREAKING NEWS / Q8 https://esq365.sharepoint.com/sites/dentsuZUNO#/knowledge/id=7987 / Q9 代表者・メンバー・公開範囲を一文 / Q10 いいえ / Q11 該当するものはない(checkbox) / Q12 利活用したナレッジはない / Q14 確認しました。(checkbox) / Q15 確認しました(radio) → 送信。
5. 送信後フォームのタブを閉じ、提出フォルダに提出記録_YYYYMMDD.mdを書き、work_statusを更新。完了報告は事務局から後日来る。

**落とし穴**
- 50MB超の添付は Playwright の setInputFiles が失敗。CDP の `DOM.setFileInputFiles`(パス指定)で添付できる。
- 送信前にタブを閉じると入力が消える。
- Q15は radio、Q14は checkbox。取りこぼすと送信が止まる(必須エラー)。
- ファイル名35文字以内・1点100MB以内の案内あり(pptx 92MB・名前36字でも通った)。100MBを超えそうなら申し送り(Q13)に格納先URLを書く。
- Q6の「追加（先頭）」は推測のまま通した(ユーザー未確認)。
