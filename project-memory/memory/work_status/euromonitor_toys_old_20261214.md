---
name: work_status/euromonitor_toys_old_20261214
description: Euromonitor 3年より前のおもちゃ(TG)24件の追加DL。途中停止・再開手順
metadata:
  type: project
---
Status: done (2026-12-14, 契約終了日)
- 旧期間(〜2023/10/22)の件数確認: 全業界299件、TG 24件(Briefing13/Opinion10/Video1)。トレンド題名27件。ユーザー指示で「おもちゃをまず取る」→ Briefing+Opinion 23件が対象、格納先は アップロード準備_20261026/Euromonitorアーカイブ_20261023 の 03_Briefing / 04_Opinion(索引xlsxは未更新=別名保存ルール)。
- 作業フォルダ: Euromonitor_レポート保存_20261023/古い期間_おもちゃ_20261210/(catalog_tg_old.json, downloads/, dl_progress.jsonl)。再開: `CDP_PORT=9226 node ../調査スクリプト/bulk.js catalog_tg_old.json downloads Briefing,Opinion`(cwdは作業フォルダ、続きから再開)。
- 進捗: 23件中5件成功(downloads 9ファイル)、失敗3(1785739/1677117/1542091 は再試行対象)、残り15件未着手。
- 停止理由: 会社Mac再起動で9226が落ち、ensure_bot_chrome.sh で起動したがツールシェル終了で再度落ちた。python Popen(start_new_session=True) で起動し直したが、Euromonitorのログインが切れておりseedで失敗。ユーザーにd.co.jp(9226)でPassportへ再ログインしてもらう必要あり。
- 教訓: 9226を起動するときはツールシェルから切り離す(start_new_session)。プロファイル=~/SalesforceExport/browser_profile。
- 同日: AI Tips週次prep.py実行(12/14週 Tips8)。Teams入力欄の下書き有無は未確認。

- 再開結果(12/14): 9226で再ログイン後に再開し、23件すべて取得(失敗0)。PDF 23件を アーカイブ 03_Briefing(13件→182+13=195) / 04_Opinion(10件→187+10=197)へコピー。pptの13件はアーカイブ形式(PDFのみ)に合わせ作業フォルダdownloadsに残置。索引xlsx(01_索引)は未更新(別名保存ルールのため要望があれば別名で更新)。
- 索引更新(12/14): `01_索引_20261214.xlsx`(3,724件、おもちゃ23件を先頭に追記)と `00_はじめに_20261214.txt`(件数・おもちゃのみ旧期間を含む旨)を別名保存。旧版は Euromonitorアーカイブ_20261023_old/20261214_追記前/ へ移動(オンライン専用化は未実施: onlineonly コマンドが会社Macに無く失敗)。
