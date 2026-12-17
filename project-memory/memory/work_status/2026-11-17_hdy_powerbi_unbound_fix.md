---
name: work_status_2026-11-17_hdy_powerbi_unbound_fix
description: HDY定点観測PowerBI更新失敗(DMTS_MonikerWithUnboundDataSources)の原因=11/16のFabric updateDefinitionで接続バインドが外れた。再バインド済み、OAuth再認証が残り
metadata:
  type: project
---

Status: done

- 原因: 11/16 夕に私がFabric API updateDefinition(masaki権限)でモデル更新→29データソースの接続バインドが全部外れた(「使用許可がないユーザーが編集したため切断」)。11/16 18:30JST以降の更新が失敗。最後の成功は15:30。
- 対処: aicon専用ブラウザ(9229, ~/.chrome-profiles/powerautomate-aicon-bot)でaiconログイン(ユーザーがログイン)。設定→ゲートウェイとクラウド接続でWeb28本=aicon共有OneDrive接続、Salesforce=競合社定点観測_Salesforceに再マップし「適用」済み(通知で確認)。
- 注意(UI): selectOptionでは適用ボタンが有効にならない。公開API BindToGatewayは個人用クラウド接続に勝手に紐付くので使わない。一度APIでバインドした後にUIを再読込→Salesforceをselectし直すと適用が有効になった。
- 残り: 両接続のOAuthトークン期限切れ(DMTS_OAuthTokenRefreshFailedError)。「接続とゲートウェイの管理」で aicon OneDrive接続(aiconでサインイン)と 競合社定点観測_Salesforce(masakiでサインイン、SSOはInPrivate/アカウント選択)の資格情報を編集→再サインイン。その後手動更新→PAフロー確認。
- 再発防止: HDYモデルを updateDefinition で更新したら、必ず終了後にバインド確認(Default.GetBoundGatewayDataSources)と手動更新テストをする。更新はenhanced refresh/aicon権限で。
- このプロジェクト(競合社定点観測HDY)のブラウザ作業はaicon専用ブラウザ9229を使う(ユーザー指示 2026-11-17)。

## 完了(2026-11-17 13:03 JST)
- Salesforce接続(masaki再サインイン)とaicon OneDrive接続(SSOで再認証)を保存。12:30 JSTのPAフロー定期更新が Completed(12:31:36)。復旧確認済み。
- 注意: 公開API(refreshes)を短時間に繰り返すと429(retry-after 120秒)で延びる。待機ループで再試行しない。手動更新はUIか、次のPAフロー実行で確認する。
- 接続の資格情報編集: https://app.powerbi.com/groups/me/gateways → 接続の行を選択→設定→「資格情報を編集する」(Salesforceはポップアップでmasakiログイン、OneDriveはaicon SSOで自動)。接続一覧は名前順で、競合社定点観測_Salesforceは最下段、aicon OneDrive接続はIDが0b7f066d。

## 追記(11/17 14:20)再バインド手順(再現可)
- モデルを updateDefinition するたびに外れる。aicon専用9229で: ①aicon token取得(get_tok.jsの9229版)→GET Default.GetBoundGatewayDataSources→POST Default.BindToGateway(gatewayObjectId=個人用クラウドのgatewayId、datasourceObjectIds=全29)。②設定ページ再読込→select 29本を value 指定+change イベント(Web28=0b7f066d…、Salesforce=024cba3c…)→「適用」(有効な1つ)をclick→「ゲートウェイ接続が更新されました」通知。③「データ ソースから切断」バナーが消えたことを確認。CDPのキー入力/最初のchangeだけでは適用が有効にならない(API bind後だと有効)。
- 更新(refresh)は本人確認が必要。
