---
name: smart_kinmu_tableau_automation_20261208
description: Smart-KINMU月次のTableau更新・公開をGUIなし・低トークンで回す仕組み(Hyper API+PAT公開)
metadata:
  type: project
---
Status: done
2026-12-08 ユーザー指示「Tableau操作も毎回やる、トークンを使わない方法を研究」。
- 方式: `.claude-sync/Scripts/tableau_refresh/`(専用.venv: tableauhyperapi, tableauserverclient)。`refresh_extract.py YYMM`=最新twbxの.hyperから当月行を削除→`Datasource(SK)/GBC_clensed_YYMM.csv`を追加→版+0.01の新twbxを保存(2611で v2.33 作成、52,120→52,833行、検証済み)。Tableau Desktop不要。
- 公開: `publish_workbook.py <twbx>`(PAT認証、`~/.config/tableau_pat.json`)。未テスト。
- 詰まり: 会社Mac 9226ブラウザはTableau Cloud(prod-apnortheast-a, site dentsugbc)に未ログイン(独自メール+パスワード、SSO無し)。ブラウザ操作は不可→ユーザーにPAT発行を依頼。
- 年月nullの行1481件は元抽出に最初から存在(正常)。
- 次: PAT受領→`--list`でワークブック名確認→公開→Web表示確認(Nov行が出るか)→月次手順化(YYMM CSV→refresh_extract→publish)。

2026-12-08 完了: PAT(名前claude、期限2027-12-08、`~/.config/tableau_pat.json` chmod600)で接続成功。社内Zscaler証明書対策に`truststore`を使用(venvに導入済み)。`publish_workbook.py <twbx> --name Smart_KINMU(GBC)_FY202611`で新規公開(月次ごとに`Smart_KINMU(GBC)_FY2026MM`を新規作成する既存運用、Smart-KINMUプロジェクト、権限は前月と同じグループ)。URL https://prod-apnortheast-a.online.tableau.com/#/site/dentsugbc/workbooks/6028833 。`verify_published.py <名>`でサーバー抽出の月別行数を確認(9月707/10月754/11月713)。
**毎月の手順(トークン最小)**: ①cleansed更新版→Excel_To_TableauCSV.py→Datasource(SK)へCSV ②`refresh_extract.py YYMM` ③`publish_workbook.py <新twbx> --name Smart_KINMU(GBC)_FY2026MM` ④verify。PAT期限2027-12-08(再発行要)。太田さんへのTableau公開連絡メールは未送(ユーザー確認待ち)。

2026-12-08 太田さん宛Tableau反映連絡メールの下書きを作成(本文は会話に提示、未送信・ユーザー確認待ち)。宛先太田さん、CC山田さん、件名「RE: 11月実績スマート勤務データ」。Status: done

2026-12-08 太田さん12/8 14:15メールへの返信全員(To太田/CC山本・小松)としてOutlook Web下書きを作成、d.co.jpで開いた。未送信。

2026-12-08 Claude artifact「GBC 勤務実態分析ダッシュボード」(slug 51e8c5ce…)をCSV再集計で2611まで更新(新版1796714628-cc3c)。旧版は2510/2511・2605/2606等が重複・ずれていたため全月をDatasource(SK)から再計算。リンクは旧版にピン留め中→ShareメニューでUpdateが必要。注意点: 2510と2511のCSVが同一内容(12,617.55h)、2609以降の電通本体比率が約50
2026-12-08 Claude artifact「GBC 勤務実態分析ダッシュボード」(slug 51e8c5ce-b7bb-4f55-a325-eae171d2d973)をCSV再集計で2611まで更新(新版1796714628-cc3c)。旧版は2510/2511・2605/2606等が重複・ずれていたため全月をDatasource(SK)から再計算。リンクは旧版にピン留め中→ShareメニューでUpdateが必要。注意: 2510と2511のCSVが同一内容(12,617.55h)、2609以降の電通本体比率が約50%に低下(区分変化の可能性)。集計: 作業時間=シリアル×24、New Core=事業区分(AC)のBX/データ/コマース、電通本体=受益者区分(AC)がDJ/DJN、月200h超=社員別合計。Status: done

2026-12-08 最終: 2510/2511のCSV重複は精査不要(ユーザー判断、過去分は遡らない)。太田さんへの返信メールはユーザー本人が送信済み。本タスク終了。Status: done
