# 世界のアドから Global Q自動格納の再開+入口ページ復活
Status: done（2026-12-14。残りはViva告知の要否のみ=ユーザー判断待ち）
- 済: PAフロー(globalq@)修正・再開、List1へ11/19〜12/10の15件追い格納、旧フロー定義バックアップ。詳細は memory `globalq_sekai_adokara_archive_flow`。
- 未: ①再開後初のライブ投稿でフローが成功するか確認(次の「世界のアドから」本編投稿後に runs を見る) ②入口ページ新規作成+「マーケット情報/ツール>一般」にカード追加(旧カード画像 SiteAssets/SitePages/Global_info_tools/…世界のアドから-KV.png あり) ③Viva告知の要否。

## 次回の続き(入口ページ復活) ※2026-12-14時点の調査結果
- 流用物: `.claude-sync/Scripts/globalq/sekai_adokara/`(README参照)。
- 「一般」の入口は quicklaunch の「マーケット情報/ツール」=`SitePages/Global_info_tools.aspx`の「一般」セクション(カード=画像+h3+説明文+リンク。ZUNO/Report from IM/Stylusが同型)。この画面の最終更新2026-11-30(Global Q名義)。現状「世界のアドから」カードは無い。
- 旧体裁: 左1/3=h3「世界のアドから ～３分で分かる、今日の国際トピックス～」+説明、右2/3=リストWP(List1, 既定ビュー「世界のアドから_最新」=最新1件)。旧説明の「メルマガ/湯沢さん連絡先」は古い(湯沢さん退社2025-07)→新説明は再開告知(2026-11-19 長谷川さん)の事実で書く: 生成AI活用・ほぼ毎営業日・Campaign/Adweek/Ad Age中心・業界再編/大型アカウント/規制/広告費動向。
- 旧ページ`SitePages/世界のアドから.aspx`(Title「情報アーカイブ」、2021-12最終更新)は他の旧特集の寄せ集めで巨大。復活は新規サブページ`info_tool_sekai_adokara.aspx`を作る方針(info_tool_sanitary と同じ骨格: hero label「海外マーケット情報/ツール」+説明+戻るボタン(Global_info_tools)+リストWP+フッター)。
- カード画像: `SiteAssets/SitePages/Global_info_tools/2668960597-世界のアドから-KV.png`(2026-03-06, 1.6MB)が既存。
- 追加でやること: List1に「過去の配信一覧」ビュー(Title+Created, 降順, 30件)を作ってリストWPに使う。書込みはGlobal Q名義(9232)で。Global_info_toolsは編集前にCanvasContent1をバックアップ。
- ユーザー確認が要りそうな点: 旧カードのバージョン履歴探索(probe9.js)は約3分かかる。Viva Engage告知(毎日投稿になるので要否)。

## 2026-12-14 続き(完了分)
- ①確認OK: 再開後初のライブ投稿(12/14(月))でPAフローSucceeded(14:19)、List1 Id1330が自動格納(題名・本文とも正常)。
- ②完了: `SitePages/info_tool_sekai_adokara.aspx` を info_tool_sanitary のコピーから新規作成・公開(hero+説明+KV画像+「最新の配信」(既定ビュー)+「過去の配信一覧」(新ビュー、30件、題名のみ)+戻るボタン+フッター)。Global_info_tools の「一般」に4枚目として新しい行でカード追加(旧KV画像、リンク先=新ページ)。表示確認済み。
- 追加物: List1に view「過去の配信一覧」(f50c783b-aa9a-4ae5-bd93-e86b85240b3e)。Global_info_toolsの更新前バックアップ=`.claude-sync/Scripts/globalq/sekai_adokara/Global_info_tools_canvas_backup_20261214.html`。生成スクリプト build_sekai_page.py / build_card.py(同フォルダ)。
- 注意: 追い格納した15件のCreatedは12/14(格納日)。一覧に登録日時を出さず題名(日付入り)だけにしたのはこのため。
- 残: Viva Engage告知の要否(毎日投稿になるため未実施、ユーザー判断)。

## 2026-12-14 追加修正
- 「最新の配信」で本文が400pxで切れる問題 → List1ビュー「世界のアドから_最新」(6fdeab67…)に行書式(CustomFormatter: 本文をpre-wrapで全文展開、列見出し非表示)を設定。全文表示を実画面で確認済み。長文Noteはグリッド表示だと400pxで切れるので、全文を見せたいリストは行書式で出す。

## 2026-12-14 Viva Engage告知を組み込み(ユーザー指示「Viva Engage告知も組み込んで」)
Status: done（初回の実投稿での成否確認のみ未）
- PAフロー(89a7a331…)の末尾に「Viva_Engageに投稿」(Yammerコネクタ PostMessageV2, 標準ティア)を追加。List1格納(項目の作成)成功後に動くので、Viva失敗でも格納は影響なし。
- 投稿先=「こちらGlobal Q編集部」(group_id 67008929792、feedIdのbase64から取得)、network_id=Default、接続=globalq@の既存Yammer接続(shared-yammer-ae18e2be…、Connected)=Global Q名義。title=TitleLine、本文=固定の紹介文+入口ページURL(info_tool_sekai_adokara.aspx)。
- 制約: コネクタは画像添付不可(表紙画像なし。[[f_vivaengage_attach_cover_image]]の例外)。試験投稿は公開コミュニティに出るため未実施。次の本編投稿(12/15以降)で runs とViva表示を確認する。
- 更新前定義=`.claude-sync/Scripts/globalq/sekai_adokara/flow_def_before_viva_20261214.json`。

## 2026-12-14 本文の改行整理(ユーザー指摘「改行が多くて見にくい」)
Status: done（フロー側の整形は次の本編投稿で動作確認）
- 原因: Teams投稿のHTML→テキスト変換で段落ごとに空行+nbsp行+引用チップ(`Axios+2`)+URL重複行(`[…?utm_source=chatgpt.com]`)が入っていた。
- 既存15件(List1 Id1316〜1330、再開後の新形式のみ)を整形して更新: 空行/nbsp行/`[http…]`行/`名前+N`行を削除、「N. 」見出しと「今日の総括」の前、題名の後だけ空行。ルール=`.claude-sync/Scripts/globalq/sekai_adokara/norm_body.py`。旧形式の過去記事(2020年代前半)は触っていない。元の本文=同フォルダ `List1_body_backup_before_normalize_20261214.json`。
- フロー: Html_からテキスト後に SplitLines→KeepLines(Query)→FormatLines(Select)を追加し、項目の作成の本文を join に変更(同ルール)。更新前定義=scratchpad flow_before_norm.json(消える可能性あり)。見出し判定は先頭が数字+「. 」(2桁まで)。

## 2026-12-15 Viva Engage投稿の失敗を修正
Status: 修正済み(次の本編投稿での成否確認と、12/15分Vivaの補完要否が残)
- 12/15 15:21 のrun: List1格納は成功、「Viva_Engageに投稿」が400 `title_not_allowed`(titleはannouncement/question/article型の投稿でしか使えない)。
- 修正: input/title を削除し、本文の先頭行に題名(`@{outputs('TitleLine')}`)+空行を入れた。更新前定義=scratchpad flow_before_vivafix.json。
- 12/15分のViva投稿は未実施(コネクタ経由では再実行不可。再実行するとList1が重複する)。
- 同日(ユーザー指示)失敗runを再実行(07:55Z Succeeded、Viva投稿も成功)。List1が二重(Id1331/1332)になったことを確認後、古い1331をごみ箱へ(1332を残す)。

## 2026-12-15 Viva本文に目次を追加(ユーザー指示「タイトル=記事の目次」)
Status: フロー保存済み(実フローでの動作確認は次の本編投稿待ち)
- フローに Trimmed→TocRaw→TocKeep→TocFmt→TocText を追加(本文の「N. 【タグ】見出し」行を抽出、【タグ】は除去、「1.」だけの行・見出しの折り返しは次行と結合)。Viva本文=題名行+【本日のトピック】+目次+固定文+URL。Vivaは項目の作成とTocText両方の後に実行。更新前定義=scratchpad flow_before_toc.json。
- 12/15本文での手元シミュレーションで1〜8番が正しく抽出されることを確認。実フローは未実行(再実行するとList1重複+Viva二重投稿になるため)。
- 同日(ユーザー指示)目次付きで再実行(Succeeded、Viva本文に目次入りを確認)。List1二重(1332/1333)の古い1332をごみ箱へ(1333を残す)。目次なしの先のViva投稿は本人が手動削除。
