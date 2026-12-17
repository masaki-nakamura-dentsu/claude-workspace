# 設定運用関連ページ(id=63) 構造確認
## 2026-11-18
Status: done（読み取りのみ・変更なし）
What: 画像Webパーツ8個を確認。全て画像Webパーツ、listId=SiteAssets、uniqueIdと実ファイル一致、fetch 200、SetteiUnyoフォルダは権限継承(ChatGBCと同じライブラリで表示OK実績あり)。RTE内<img>・base64なし。バナーもSiteAssets参照。リンクはlinks.linkUrlと<a>の2点で保持。
Issue: 外部リンク3件(forms.office.com / aicon OneDrive / app.powerbi.com)に openLinkInNewTab 未設定。properties.linkUrlは未設定(ChatGBCとの差、表示には影響なし見込み)。
Next: 本人OKで外部3件を新しいタブ設定にする。

## 2026-11-18 追記（外部3件を新しいタブ設定）
Status: done
What: act1(forms)/act2(aicon OneDrive)/kpi(PowerBI)の画像Webパーツに openLinkInNewTab=true を設定して公開。他のプロパティは不変。バックアップ: scratchpad/live63.json（変更前）。
