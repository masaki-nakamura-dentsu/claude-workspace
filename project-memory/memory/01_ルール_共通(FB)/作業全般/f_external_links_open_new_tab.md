---
name: f_external_links_open_new_tab
description: 別サーバー(別ドメイン)へ飛ぶリンクは必ず新しいタブで開く設定にする（SharePointの画像Webパーツ・テキストリンク・HTML等すべて）
metadata:
  type: feedback
---

同じサーバー(ドメイン)以外へ飛ぶリンクは、必ず新しいタブで開く設定にする。SharePoint、HTML、資料内リンクなど全成果物で共通。

**Why:** 2026-11-18 ChatGBC紹介ページのカード画像（ChatGPT/Dify行き）を、本人から「新しいタブで開くように。今後も共通ルール」と指示された。

**How to apply:**
- SharePoint画像Webパーツ: properties に `openLinkInNewTab: true`（linkUrl と併せて設定。SPFxバンドルで確認したプロパティ名）。
- SharePointテキスト(RTE)リンク: `target="_blank" rel="noopener noreferrer"`。HTMLも同様。
- 同一サイト内のリンクは通常どおり。リンク作成・復元の際は外部リンクの設定漏れを保存後に件数で検証する。関連: [[f_sharepoint_image_replace_keep_properties]]
