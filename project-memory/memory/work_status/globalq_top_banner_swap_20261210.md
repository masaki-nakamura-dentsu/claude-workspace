# Global Q TOPバナー差替え(2026-12-10)
Status: done
- 依頼: 2番目をPeople Modelバナーに差替え、5番目を外す。ほか3枚は据え置き。
- 原因: ページ本文(CanvasContent1)が10.2MB。slickに画像がimg1-5とsrcで2重に入り、REST/保存の上限2,097,152バイトを超え保存エラー。
- 対応: 4枚をJPEG q55(各85〜217KB)に再圧縮→本文1.87MB。2番目=info_tool_Global_People_Model.aspxへリンク。5番目は画像・リンク・srcから削除。MERGEで更新→publish(版386.0)。
- 書込み方法: savepage APIはHTMLを受けない(JSON期待)。ValidateUpdateListItemは255字制限。`items(390)` MERGE+If-Match:* が通る。要checkoutpage→publish。
- 元の本文: スクラッチパッド cc_backup_20261210.html(消える可能性あり)。直前の編集者は佐藤文さん(版385)。
- 関連 [[globalq-top-banner-slick-webpart]]
