---
name: pipeline_excel_autosave
description: 山本高之さんから届くパイプラインExcelを自動保存しTeamsへ報告するlaunchdジョブ(会社Mac)のパラメータ
metadata:
  type: project
---

2026-12-09 設定(本人指示)。「山本隆さん」と言われたが実際の送信者は山本 高之(yamamoto.takayuki@dentsu.co.jp)。

- 検知: `~/OutlookExport/parsed_emails.jsonl`(20分ごと同期)のInboxで、差出人=山本高之・本文に「パイプライン」とSharePointの`/:x:/`リンクがあるメール。Teams側は同じファイルなのでメールのみ監視。
- 取得: d.coのbotブラウザ(会社Mac port 9226)でリンクに`download=1`を付けて保存。ファイル名はSharePoint側の名前(例 2026パイプライン 1202.xlsx)。
- 保存先: Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/パイプライン。同名で中身(サイズ)同じなら保存しない、違えば `_YYYYMMDD` を付ける。
- 通知: 保存したら `[OK] パイプライン保存: <ファイル名>`(報告のみ)。取得失敗は `[WARN]`(30分後に再試行)。
- 実行: launchd `com.nakamura.pipelinesave`(WatchPaths: parsed_emails.jsonl更新の直後+10分ごと保険)、スクリプト `.claude-sync/Scripts/pipeline_save/pipeline_save.py`、状態 `state.json`(処理済みmessage_id)、ログ `~/OutlookExport/pipelinesave.log`。
- 注意: リンクは常に最新版を落とすので、ファイルの中身は届いた日以降の状態。会社Mac専用(他Macでは動かさない)。

**Why:** 毎月届くパイプライン資料を手動DLする手間を省く。 **How to apply:** 条件(差出人・保存先・頻度)を変える依頼はこのジョブを直す。

## 経緯・決定(2026-12-09)
- 本人判断: 到着から保存まで最大20分前後(メール取り込み20分間隔が上限)で十分。取り込み短縮・Outlook直接監視は不要。
- 12/2版(2026パイプライン 1202.xlsx)と1104版(リンク先は最新内容で落ちる)を手動で保存済み。
