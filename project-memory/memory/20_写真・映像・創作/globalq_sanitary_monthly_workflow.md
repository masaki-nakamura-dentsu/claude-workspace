---
name: globalq_sanitary_monthly_workflow
description: 毎月のサニタリーレポート(Dropbox)→Global Q「資料：サニタリーレポート」格納→Viva Engage告知の調査結果と手順案(2026-11-17調査、未承認・未実行)
metadata:
  type: project
---
ユーザー指示(2026-11-17): 毎月Dropboxに入るサニタリーレポートをGlobal Qへ格納し告知する業務を、次回からClaudeが行う。[[globalq_ooh_monthly_workflow]] [[globalq_4koma_publish_workflow]] [[f_globalq_vivaengage_post_as_globalq]]

**背景**: 中牧莉香さんが制作し、百々さん経由でDropbox共有(2026-11-16 Teams。「サニタリーレポートは来期も継続予定」)。これまでは中牧さん(または編集部)が手作業で格納していた。

**元(Dropbox)**: `Work/Client/Unicharm/Gメディア報告会共有用/2026年/サニタリーレポート/<N>月/` 。中身=12か国pptx(インド日本語版+India英語版含む計13)+サニタリー記事サマリーYYYYMM.xlsx。Dropbox上はオンライン専用(0バイト)→`open -g`でDL。月フォルダ名とファイルのYYYYMMは同じ数字(9月=202609)。最新=9月(2026-10-22納品、ブラジル/ロシアの出典PDF追加は10-26)。

**格納先**: SharePoint globalonedentsu ライブラリ「資料：サニタリーレポート」=`/sites/globalonedentsu/DocLib12`(OneDrive同期=`~/Library/CloudStorage/OneDrive-電通/Global Q_資料：サニタリーレポート/`)。サブフォルダ=サマリー/中国/インドネシア/タイ/印度(日本語)/India(英語)/台湾/ベトナム/ブラジル/ロシア/豪州/シンガポール/ミャンマー/フィリピン。ファイル名は国名_サニタリー業界情報収集YYYYMM.pptx。閲覧ページ=`SitePages/info_tool_sanitary.aspx`(ライブラリ表示WPなので月次のページ編集は不要。Modifiedは2026-08-24)。

**2026-11-17時点の格納状況**: 202606まで格納済(2026-08-24)。202607・202608は中牧さんが2026-11-16 13:05〜に格納(インドネシア202608のみ11-17再アップ)。**202609は未格納**。

**告知**: ① Viva Engage「こちらGlobal Q編集部」(Global Q名義、9232)。過去文面: 「サニタリー業界レポート26年5月号が発行されました！/今回は下記の国になります。/中国、インドネシア、タイ、インド、台湾、ベトナム、ブラジル、ロシア、豪州、シンガポール、ミャンマー、フィリピン/詳細はこちらから：/サニタリー業界レポート info_tool_sanitary(https://esq365.sharepoint.com/sites/globalonedentsu/SitePages/info_tool_sanitary.aspx)」。履歴: 25年12月号=2026-02-03、26年1・2月号=03-23、26年5月号=07-22、26年6月号=08-24(格納当日に投稿。**月号表記=ファイル名YYYYMMの月**)。② 「更新情報」: List4(新着情報)・List5(広告事情更新情報)を全件調べたが**サニタリーの項目は1件も無い**=サニタリーは更新情報リストを使っていない(要ユーザー確認:別の場所を指していないか)。Teams告知の履歴も無し。

**未決(ユーザー確認待ち)**: 202607・202608の告知要否(中牧さんが格納済、Viva投稿履歴なし)、202609の扱い、更新情報の意味、自動化(launchd)の方式。

## 2026-11-17 実施・決定
- ユーザー決定: 9月号は格納から。告知(Viva・更新情報の要否)はユーザーが関係者に確認中。2回目以降はOOHと同様に毎日9:00チェック。
- **202609を格納済み**(DocLib12へ14点、REST経由、サイズ照合OK。出典PDF2点は格納せず)。注意: Dropbox上のファイル名はNFD。NFCに正規化しないと国名マッピングが外れる。`open -g`はPowerPoint/Excelで開いてしまう(ロックファイル~$が残る。サマリーxlsxがExcelで開いたまま→ユーザー側で閉じてもらう)。
- **自動化**: `~/GlobalQSanitary/run.sh`+`prompt.md`、launchd `com.nakamura.globalqsanitary`(毎日9:00)。Dropbox最新月フォルダ>202609なら格納。state: `stored_YYYYMM`/`announced_YYYYMM`/`notified_stored_YYYYMM`。**告知は `state/announce_enabled` ファイルがあるときだけ実施**(ユーザー確認後に touch。今は格納のみ)。ログ `logs/YYYYMM.log`。
- 告知の確認結果が出たら、この memory とスクリプトの告知方針(更新情報の要否・7〜9月号の扱い)を更新すること。

## 2026-11-17 告知承認・実施
- ユーザー承認: Viva Engage と Global Q更新情報(List4)の両方を毎回自動投稿してよい。過去の書き方に合わせる。`state/announce_enabled` 作成済み=毎月、格納→List4→Vivaまで自動。
- 今回(26年7〜9月号まとめ、先例=1・2月号まとめ)実施: List4 #824「情報ツールのサニタリーレポートに「サニタリー業界レポート 26年7月号〜9月号」がアップされました！」(OOH #816の型、リンク先=info_tool_sanitary)。Viva=過去文面の型で「26年7月号〜9月号が発行されました！」を Global Q名義で投稿・画面確認済み。`announced_202609` 作成済み。
- Viva投稿の操作: 9232のコミュニティページで「Share thoughts, ideas, or updates」クリック→各行typeしEnter→URL+スペース→Post。

## 2026-11-26 オンライン専用ファイルのDL方法(202610号で確認)
- `brctl download`(iCloud未設定でエラー)と `cat` では実体化しない。`open -g -j -a Preview <file>` でPowerPoint/Excelを起動せずに実体化できる。終了後 `pkill -x Preview`(自分が起動した場合のみ)。
- SharePoint格納後、pptxのサイズが数百B増えることがある(メタデータ追記)。差があれば zip内CRCで本体一致を確認する。
- Global Q(9232)がログイン切れだと List4・Viva とも不可。run.shの通知は格納時の1回だけで、再試行の失敗は通知されない。
