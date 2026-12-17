---
name: 20261117_germany_europe_creds_register
description: 山本高さん依頼(11/17メール「クレデンシャル」)=石川さん経由の欧州電通クレデン4点を圧縮→GBCクレデンチャネル「ドイツ」へ格納→Teams告知(勝又さん定型)
metadata:
  type: project
---
Status: in_progress (2026-11-17)
- 依頼: 山本高之さんメール(11/17 12:47)。AP1部石川さん→山本高、英国横野さん提供の欧州電通/ドイツイベントケーパ4点(OneDrive共有リンク、石川さんのesq365-my)。私=Teams発信＆格納、中牧さん=アレココ格納(定例で確認)。
- 4点: ①dentsu-ce-creds-v1-0_wip(640MB) ②One Dentsu_Creds Presentation(DACH) ③Sales Mastery_Creative_24.02.26(154MB) ④dB2B_Events_Paid Media 101_May 2026(89MB)
- 本人指示: 640MBは大きすぎるのでPPTX圧縮(画像・不要スライド削除等)。
- 圧縮方針: 動画=幅960/CRF30、GIF=幅540/10fps/64色、PNG=1600px+減色、JPEG=2000px/q78。スライド削除はしていない(内容不変)。ffmpegは pip imageio-ffmpeg のバイナリ。スクリプト /private/tmp/claude-503/de_work/comp.py。
- 結果: ①640→86MB(de_work/…_compressed.pptx、PowerPointで開いて確認依頼済)。②取得中 ③④圧縮中。
- 作業フォルダ: /private/tmp/claude-503/de_creds, de_creds2(ダウンロード)、de_work(圧縮)。
- ダウンロード: CDP9226で共有リンク+&download=1(expect_download)。大容量は時間がかかり、並列/再実行で0バイト/canceledが出る→1本ずつ。
- 格納先: GBCarekoko/Shared Documents/02．クレデン共有チャネル/各国Dentsu拠点クレデンシャル＊…/ドイツ＊… (SharePoint REST、大容量は分割アップロード)。fetch_channel_listing.py参照。
- 残: ②取得 ③④圧縮 全点を格納 → Teams告知(GBC>02．クレデン共有チャネル、勝又さん定型、本人OK後に投稿) → 中牧さん/山本高さんへ報告。

- 2026-11-17 14:0x 追記: ①86MB ③44MB ④21MB圧縮済み(de_work)。②DACH(500MB)は取得済み・圧縮実行中。本人から「アレココ格納もClaudeが担当(中牧さんメールあり、本文は未確認)」と追加依頼。スキル arekoko-knowledge-register は広告事情用→今回(欧州クレデン)は、タグ66(欧州)/staff/要約を変える必要。クレデン系の前例項目をregister.jsで確認予定。要確認: アレココ1件にまとめるか4件か(推奨=1件)。
- 再開文: 「欧州電通クレデン4点の格納とTeams告知の続き。work_status/20261117_germany_europe_creds_register を読んで」

- 2026-11-17 15:4x 追記: アレココ4件登録完了 = ID294(CE Credentials)/295(One Dentsu Creds DACH)/296(Sales Mastery Creative)/297(dB2B Events Paid Media 101)。staff=石川友明(367)、タグ=クレデン資料(1)+欧州(66)+英語(80)ほか(各件)。pptx+pdf+サムネ格納済。素材=/private/tmp/claude-503/de_final(spec1-4.json)。
- 残: ①GBCクレデンチャネル「ドイツ」へ4点格納(SharePoint Shared Documents) ②Teams告知(本人OK後) ③中牧さん/山本高さんへ報告。タグ追加は本人了承済み、アレココ4分割も本人了承済み。

- 2026-11-17 16:0x 追記: ドイツフォルダ(各国Dentsu拠点クレデンシャル＞ドイツ)へ圧縮pptx4点を格納済み。残=Teams告知文を本人確認→投稿(本人OK後)。中牧さん/山本高さんへの報告は本人が行う(Claudeは不要)。

- 2026-11-17 16:3x 追記: Teams告知を「02．クレデン共有チャネル」に投稿済み(GBCチームメンション＋石川友明さんメンション＋pptx 4リンク)。本人OK済み。報告メールは本人が実施。Status: done

- 2026-11-17 アレココ「お知らせ・更新情報」(Lists/List2): ID247-250がKnowledges登録(294-297)に連動して自動作成済み(作成者=システム、リンクなし、日付11/16)。リンク(Knowledge.aspx#Detail/294-297)と日付(11/17 JST)を追記修正。前例=ID245/246(リンク付き)。Global Q List5/List4/Viva Engageは広告事情用のためクレデンでは不要と判断(要本人確認)。
