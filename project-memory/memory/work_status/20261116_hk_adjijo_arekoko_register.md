---
name: 20261116_hk_adjijo_arekoko_register
description: 王さん提供「2026年版香港広告事情」のアレココ格納〜Teams/Global Q告知(ベトナム前例と同手順)の進捗
metadata:
  type: project
---
Status: done (2026-11-16)
- 依頼: 王さんから香港広告事情(Dropbox PW=dentsu, 2026年版香港広告事情20261116.pptx 93MB/77枚)。前回(ベトナム)同様に処理。格納もClaudeが会社アカウントでやってよい(本人指示)。
- 手順は新スキル `arekoko-knowledge-register`(~/.claude/skills/)に集約: register.js(REST登録+チャンクUP)、SKILL.md(全体フロー・タグID・前例288/281)。国タグ香港=57。
- 作業フォルダ: /private/tmp/claude-503/hk_dl/ (hk.pptx=取得済、2026年版香港広告事情20261116.pptx)。
- PDF: LibreOfficeは表紙の日本語が豆腐化→不採用。PowerPointのAppleScript書き出しは-1712タイムアウト(93MBで重い)。要再試行(with timeout of 1800 seconds / background)。
- 残: ①PDF+サムネjpg ②spec.json作成(summary/keyword/associatedCompany=資料から。タグ[10,57,18], staff=39, publicStart=2026-11-15T15:00:00Z) ③register.js実行→ID確認 ④王さん等への返信案・Teams告知案・Global Q 3点セット(Viva EngageはGlobal Q名義/9232、本人確認後)。
- スライド概要: 基礎情報(人口740万/祝祭日/GDP)、広告費2025=197億HKD(-3.3%)・デジタル78%・TV9%、TV(TVB/ViuTV/i-CABLE/Now TV・アドレサブル)、ネット(SimilarWeb/eMarketer)、新聞・雑誌・ラジオ・OOH。出典: Dentsu Global Ad Expenditure Forecasts May 2026, CCS 2025 HK(18歳以上), eMarketer, SimilarWeb, GWI, Nielsen, CSM。
- 2026-11-16 17:40 **アレココ格納完了**: Knowledges ID=291「2026年版 香港広告事情」(公開日2026-11-16、タグ[10,57,18]、担当=王、market=香港、サムネ設定済)。DocApp/Knowledge/291/ に pptx(92,975,484B)+pdf(17,196,985B)。pdfはPowerPoint書き出し(sha一致)、pptxはSharePointが customXml/docProps/[trash] を追記するためsha不一致だが全スライド同一・zip正常(正常動作)。register.jsは応答JSON解析で一度落ち(ID291作成後)→existingId再開機能を追加済み。
- 残: 王さん/山本高さん/中牧さんへの返信(本人送信)、Teams「ナレッジ推進とクレデン共有チャンネル」告知、Global Q 3点セット(List5/List4/Viva Engage=Global Q名義 9232)。いずれも外部公開操作のため本人確認後。

- 2026-11-16 18:06 **Teams告知 投稿完了**(GBC>02．クレデン共有チャネル、本人OK後に送信)。本文=前回定型、「GBC」「王 艶琴 Yenchin Wang」はメンション、リンクは pptx直URL(DocApp/Knowledge/291/2026年版香港広告事情20261116.pptx)をCtrl+K挿入、プレビューカードは本人がリンク貼付で生成。返信メールは本人が送信済み(不要)。
- 教訓: 会社Mac9226のTeamsはサイドバー再描画でプログラムのクリックが別チャンネルに当たる→ウィンドウを前面に出して**本人にチャンネルを開いてもらう**のが確実。入力はkeyboard.type+@メンション候補Enter+Meta+Kでリンク。pbcopy→Meta+Vの貼付は効かなかった。作業後はウィンドウを(-2301,-1112)へ戻す。
- 残: Global Q 3点セット(List5/List4はREST登録、Viva EngageはGlobal Q名義=9232、名義違いなら本人依頼)。Status: in_progress

- 2026-11-16 Global Q 3点セット完了(すべて9232=globalq@dentsu.co.jp経由、本人の内容確認OK後): ①List5(広告事情更新情報) ID46「「2026年版香港広告事情」が格納されました。」更新日2026-11-15T15:00Z ②List4(新着情報・ニュース) ID821(Title空、field_2=info_tool_Koukokujijo.aspxリンク+「2026年版香港広告事情」が追加) ③Viva Engage「こちらGlobal Q編集部」にGlobal Q名義で投稿(表示確認済み)。Global Q側サイト=esq365.sharepoint.com/sites/globalonedentsu、リスト名は getbytitle('広告事情更新情報')/('新着情報・ニュース')。重複チェックは'2026年版香港'で絞る(旧2020年香港項目があるため)。Status: done
- 教訓: Global Q関連は最初から9232を使う。[[browser-account-routing]]に追記済み。
- 2026-11-16 追記: Viva Engage投稿に表紙画像(_File_…pdf__File_.jpg)を追加(投稿の…>Edit>画像ボタン>Save)。ユーザー指示=VivaEngageはリンクがカード化しないので、今後の告知は**表紙/バナー画像を直接添付**する。
