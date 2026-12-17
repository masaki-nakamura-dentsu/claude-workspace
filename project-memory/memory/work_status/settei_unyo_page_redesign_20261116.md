# アレココ「設定運用関連」ページのデザイン刷新
## 2026-11-16
Status: done
What: 設定運用関連.aspx(id=63)を刷新し公開。入口カード3枚(アンカー移動)、設定リクエスト=主ボタン1+副2、利益スプリット=PowerApps維持+一覧見出し、KPI=PowerBIカード(GM以上バッジ)。画像は SiteAssets/SetteiUnyo。スキル visual-design-principles を新規作成。元は ~/.local/share/claude-playwright/settei_unyo_canvas_before_20261116.html に退避。
Next: 他ページ(旧ページ)も同じ型で揃える場合は依頼待ち。

## 2026-11-16 追記（階層の修正）
Status: done
What: 「上の入口3つ=大分類、設定リクエスト3リンク=小分類」の強弱が弱いと指摘。入口を濃紺塗り・大きな文字(46px)に、下の3つを淡灰の小さな行リンク(28px/130px高)に変更し公開。画像は同名上書きだとキャッシュで古いまま→ファイル名に _02 を付けて入れ直す。

## 2026-11-16 追記（Forms推奨の文言）
Status: done
What: 「設定リクエスト関連」見出し下に「運営側の推奨＝Salesforce上の案件のFormsリンクから出す(案件情報が引き継がれる)。下のボタンからも可」を追記し公開(checkout→MERGE→checkin major)。サイトは GBCarekoko、page id=63。バックアップ: scratchpad/live63_backup_20261116.html。※「ホームズリンク」はFormsリンクの音声誤変換と解釈。

## 2026-11-16 追記（画像消失の復元）
Status: done
What: ユーザーが文言編集した後、入口カード3枚+設定リクエスト3リンクの画像7枚が消えた(RTEが空に)。ユーザー編集版を土台に、空になった7コントロールのRTE中身だけ戻して公開。文言(「基本的に〜赤字太字」等)はユーザー版を維持。教訓: SharePointで本人が編集すると画像入りRTEが空になることがある。ページ編集後は画像の有無を確認。

## 2026-11-16 追記（画像消失の根本対策）
Status: done
What: 見出しの色変更でまた画像7枚が消えた。原因=テキストWebパーツ(RTE)内の<img>は、本人がエディタで編集・保存すると空にされる。対策=7枚を「画像Webパーツ」(webPartId d1d91016…, imageSourceType 2, linkUrlでリンク)に置換して公開。本人の色変更は維持。ページ作成用の型は ChatGBCページ(id=65)と同じ。
