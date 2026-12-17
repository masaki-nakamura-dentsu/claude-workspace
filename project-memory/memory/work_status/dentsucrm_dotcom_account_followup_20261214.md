---
name: dentsucrm_dotcom_account_followup_20261214
description: DentsuCRM_GBC用dentsu.comサービスアカウント申請(RITM1874765)の進捗調査と、旧masaki.nakamura@dentsu.com復活の問い合わせ(2026-12-14)
metadata:
  node_type: memory
  type: project
  originSessionId: be062ff1-39fc-47cf-8413-eeb70aa8b6b4
  modified: 2026-12-14T08:59:13.190Z
---

Status: waiting(ダニアルさんの返信待ち)

- 調査(12/14): ServiceNow申請 RITM1874765 は12/1 14:04に起票済み。承認待ちの通知が出たまま、12/14まで承認・却下・追加確認の連絡なし。承認者は未確認(データ所有者/事業主に山田さんを仮置きしていた)。
- ライセンス・費用の質問(申請補足欄)にも回答なし。
- 本人が12/14にGlobal RDSのダニアルさんへTeamsで問い合わせ済み(①RITMの進捗/承認者 ②旧 masaki.nakamura@dentsu.com の復活可否とライセンス)。下書きは私が作成、送信は本人。
- 旧アドレスの申請記録はローカルのOutlook/Teamsに無い(dentsu.com宛の受信はGlobal Q配信のみ)。
- 次: ダニアルさんの返信を確認 → 承認者が山田さんで止まっていれば山田さんへ依頼。返信が数営業日無ければ再確認。

関連: [[overseas_ms365_crm_design_20261111]]

## 2026-12-16
- 12/15 IMのジェニー・デイさん(ServiceNow SCTASK1877904)から、RITM1874765にソリューションデザイン(構成図+コンポーネント一覧: 所有者/自動化と接続/データとアクセス/サポートと復旧)の添付依頼。
- 本人回答: ビジネスオーナー=バックアップオーナー=本人 / 実行IDは現在共有ID、.comアカウントが貰えればそれで作業 / 外部送信なし(co.jpとcomのみ) / 機密度=社外秘。
- 構成図: DentsuCRM_GBC/メモ/DentsuCRM_GBC_構成図_20261216.png(+html)。返信文は下書き済み、送信は本人(ServiceNow上)。
- ダニアルさん(Teams)への問い合わせ(進捗/旧アドレス復活)は返信待ち継続。

## 2026-12-16(続き) 返信を入力済み・送信待ち
- 体制変更(本人): ビジネスオーナー=近藤洋平(kondo.yohei@dentsu.co.jp)、バックアップ=岩田正樹、技術サポート=中村。山田さんは1月異動。
- ServiceNow RITM1874765(会社ブラウザ9226、タブ開いたまま)の返信欄に本文入力+構成図(_20261216_01.png)添付済み。送信ボタンは本人が押す。
- 申請書の「データ所有者/事業主/アカウント所有者」は MASAKI NAKAMURA(山田ではない)。ラインマネージャー欄はKEITA YAMADA(システム既定)。

## 2026-12-16(続き2) 送信済み — Status: waiting
- 本人がServiceNow RITM1874765へ返信(構成図付き)を送信。ジェニー・デイさんの回答待ち。
- 待ち2件: ①ジェニーさん(ServiceNow、サービスアカウント評価) ②ダニアルさん(Teams、旧masaki.nakamura@dentsu.com復活・進捗)。
- 返信が来たら: GoToチケット更新メール(GoTo_update@dentsu.com)をOutlook exportで確認 → 内容に応じ回答を下書き。Premium要否・承認者(ラインマネージャー山田さん)の質問が来る可能性。

## 2026-12-16(続き3) 旧アドレス復旧
- 本人報告: 旧 masaki.nakamura@dentsu.com は復旧済み。待ち②(ダニアルさん)は解消。
- 残り: ①ジェニーさん(ServiceNow RITM1874765 / SCTASK1877904)の回答待ち。旧アドレスで足りるなら、サービスアカウント申請の取り下げ/要否はジェニーさん返信を見て判断。
- Status: waiting(ジェニーさん返信待ち)

## 2026-12-16
Status: done
What: dentsu.comのOutlook/Teamsを確認可能に。9233専用ブラウザ、outlook CLIにOUTLOOK_ACCOUNT=com切替、teams_com_list.js追加。詳細は dentsu_com_account_access。

## 2026-12-17 ジェニーさん追加質問(接続と権限/復旧/為替API)への返信案
- 返信案: DentsuCRM_GBC/メモ/ServiceNow返信案_RITM1874765_20261217.txt(送信は本人)。
- 実機確認(12/17): フローは8本(構成図の7本に「一覧CSV出力」=Excel Online+SharePoint・実行者接続 が漏れ)。Teams投稿フローなし。為替取得はPAではなく会社Macのlaunchd(update_fx.js)。停止中=未報告リマインド/類似案件メール。PBI更新=aicon、毎日7:00/13:00、失敗時メール。プレミアムコネクタなし。
- 本人判断待ち: ①本番の為替=事務局が月1手入力で良いか ②岩田さんをフロー共同所有者+PBIワークスペースAdminに追加(権限付与、OK後に実施)。
- Status: in_progress(本人の確認・送信待ち)
- 12/17 返信案をServiceNow RITM1874765(9226、sc_req_item sys_id=91478d833bb49b10fe20789aa4e45ab6)の入力欄#post-inputに入力済み(未送信)。送信は本人。岩田さんの共同所有者追加は未実施。Status: waiting(本人の送信)
- 12/17 本人指摘: 「co.jp(aicon)は日本側の試作で、dentsu.comへ移したい」がジェニーさんに明確に伝わっていなかった(申請理由は.com上で構築中と読める)。前提の段落と「今後Teams通知の可能性」を返信欄に追記(未送信)。Status: waiting(本人の送信)

## 2026-12-17(続き) 返信送信完了 — Status: waiting
- 本人がServiceNow RITM1874765でジェニーさんへの返信を送信(本人報告)。ジェニーさんの回答待ち。
- 送信した返信での約束(本番稼働前に実施): ①岩田さんをフロー共同所有者+PBIワークスペースAdmin+PBI失敗通知先に追加(権限付与、未実施) ②手順書を作り、岩田さんが接続差し替え・復旧できることを実地確認し、RITMで報告 ③本番の為替は事務局の月1手入力(launchdのupdate_fx.jsは廃止)。
- ジェニーさんへの確認依頼: dentsu.comのデータポリシーで SharePoint/O365 Outlook/Excel Online/Teams が許可されるか、サービスプリンシパルとユーザーアカウントの区分。
