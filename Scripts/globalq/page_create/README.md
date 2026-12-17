# Global Q 4コマ新話ページ(下書き)作成 (2026-12-16, 第17話で作成)
前提: 会社Mac 9226 に esq365 の SitePages タブが1つ開いていること(sp_lib.js が使う)。node は ~/.local/share/claude-playwright で実行(playwright解決のため)。
1. 画像: full=幅1456、panel1=幅1420(1コマ目枠を切出し) → up.js で SiteAssets/SitePages/4koma_NNN/ にアップ(uniqueId取得)
2. canvas: 前話(NN-1)ページの CanvasContent1 を取得し置換(タイトル/画像パス・uniqueId・高さ/前話ボタン/まとめ blockquote)
3. mk.js: POST /_api/sitepages/pages (Name=4koma_NNN.aspx) → リストitems(ID) MERGE で CanvasContent1 と BannerImageUrl(getpreview.ashx?...guidFile=<uniqueId>) を書く
4. chk.js: DOMで表示確認。自分で開いたタブだけ /json/close/<id> で閉じる(既存タブを page.close しない)
公開・前話への次話ボタン・TOP・List4・ESQ・Teams・Viva は globalq_4koma_publish_workflow(公開OK後)。
