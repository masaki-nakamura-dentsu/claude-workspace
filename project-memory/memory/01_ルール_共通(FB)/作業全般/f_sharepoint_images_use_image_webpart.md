---
name: f_sharepoint_images_use_image_webpart
description: SharePointページに画像を入れるときは必ず「画像Webパーツ」を使う。テキストWebパーツ(RTE)内の<img>やbase64は不可
metadata:
  type: feedback
---

SharePointのページに画像を入れるときは、必ず画像Webパーツ(webPartId d1d91016-032f-456d-98a4-721247c305e8、imageSourceType 2、リンクは linkUrl)で入れる。

**Why:** 2026-11-18 ChatGBC紹介ページで、RTE内の<img>が他の人(リンク経由の閲覧者)に壊れて見えた。base64のdata URIはRTEに保存するとSharePointがsrcを除去して画像が消える。設定運用関連ページでも本人編集でRTE画像が空になった。本人から「別のSharePointでも発生。必ず画像のパーツで」と指示。

**How to apply:** メタデータ(siteId/webId/listId/uniqueId/幅高さ)は画像の保存先ライブラリと一致させる。保存先を変えたらuniqueIdも取り直す。関連: [[f_sharepoint_permission_change_needs_explicit_ok]]

追加(資料・スライド側の旧メモを統合): アレココ「設定運用関連」(GBCarekoko, id=63)で、本人が文言・見出し色を直すたびにRTE内の<img>が空になった(2回発生)。画像Webパーツは controlType 3、serverProcessedContent.imageSources+customMetadata に siteid/webid/listid/uniqueid/幅高、links.linkUrl と properties.linkUrl にリンク。画像は SiteAssets へ上げ、REST で UniqueId を取る。公開前後に画像件数を確認し、本人編集後は差分を取って画像が残っているか見る。関連 [[f_visual_design_skill_and_sharepoint_page_write]]
