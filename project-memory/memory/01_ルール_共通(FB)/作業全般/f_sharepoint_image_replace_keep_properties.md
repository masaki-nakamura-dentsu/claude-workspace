---
name: f_sharepoint_image_replace_keep_properties
description: SharePointページの画像を差し替え・移動するときの注意（画像Webパーツのプロパティとリンクを変えない、base64不可、解決した構成）
metadata:
  type: feedback
---

SharePointページの画像は「画像Webパーツ」＋元の保存先ライブラリ参照（例: SiteAssets/ChatGBC）の構成が、他の閲覧者にも表示される。差し替え・修正時はプロパティ（webPartId、listId/siteId/webId、uniqueId、幅高さ、altText、**linkUrl**）を変えない。

**Why:** 2026-11-18 ChatGBC紹介ページで、リンク経由の閲覧者に画像が壊れて見えた。RTEの<img>→SitePagesへコピー→base64と試行錯誤する中で、4枚のリンク(linkUrl)が消えてしまい、本人から「リンクになっていない」「差し替えてもプロパティが変わらないように」と指摘された。最終的にSiteAssets参照＋画像Webパーツで表示OKになった。base64はRTEで保存時にsrcが除去される。

**How to apply:**
- 画像ファイルを差し替えるときは、ファイル自体を上書き（同名・同uniqueId）するか、Webパーツ内の変更箇所だけ書き換える。Webパーツを作り直すなら、作り直す前の canvas から linkUrl・altText・uniqueId を必ず控えて引き継ぐ。
- 保存後に「リンク件数・listId・uniqueId」が変更前と一致するか検証する。変更前の canvas は必ずバックアップ。
- リンクは properties.linkUrl・serverProcessedContent.links.linkUrl・<a data-sp-prop-name="linkUrl"> の3点セット。
- 閲覧者権限の変更が要るときは本人許可が先。関連: [[f_sharepoint_images_use_image_webpart]]、[[feedback_sharepoint_permission_change_needs_explicit_ok]]
