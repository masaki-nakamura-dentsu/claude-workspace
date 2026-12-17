---
name: outlook_web_internal_api_probe_20261103
description: Outlook Web(outlook.cloud.microsoft)の内部REST API(/api/v2.0/me/messages)をログイン済みブラウザ(9231)のBearerトークンで直接読めることを2026-11-03に検証。メール取り込みをPower Automate/OneDrive無しにできる可能性
metadata:
  node_type: memory
  type: project
---

2026-11-03、[[local_work_data_export]] の取り込みをやり直す検討として、Outlook Webが内部で使うAPIを個人Macの会社ブラウザ(9231、[[browser_account_routing]])で調べた。

**判明したこと(すべて読み取りのみで検証)**
- OutlookはBearerトークン付きで `/owa/service.svc`(Actionヘッダ)と `/api/beta/me/...`, `/ows/...` を呼んでいる。
- MSALのトークンはlocalStorage内で暗号化されており直接は読めない。CDPの `Network.requestWillBeSentExtraInfo` で、画面自身が送るAuthorizationヘッダを拾うと使える(aud=outlook.office.com、appid=Outlook Web、有効約16時間)。
- そのトークンでnodeから `GET https://outlook.cloud.microsoft/api/v2.0/me/messages?$top=..&$select=..` が **200**(v2.0もbetaも)。受信/送信フォルダ(`mailfolders/inbox|sentitems/messages`)も可。
- 本文つきで100件/ページ(約3.6MB)、`@odata.nextLink` でページ送りできた。
- `.../messages/delta` は「Id is malformed」で400(フォルダ別名のままでは不可。実フォルダIDで要再試験)。差分は `$filter=ReceivedDateTime ge ...` で代替できる見込み。
- Playwrightの `connectOverCDP` は9231ではタイムアウトした(タブが多い等)。生のCDP(WebSocket)なら動く。

**未解決/注意**
- トークンをブラウザ外(node)で使うのは、情報セキュリティ上の確認が望ましい(自分のメールの読み取りのみ・同一セッション)。
- 実際の取り込みスクリプト化、既存jsonl/SQLiteとの重複排除(InternetMessageId)は未着手。

**How to apply:** 取り込み方式を作り直すときは、Power Automate→OneDrive経路の代わりにこの経路を第一候補にする。作る前にユーザーの了承を取る。

## 実装(2026-11-03、ユーザー承認済み。既存のPower Automate経路は残す)
- `~/Scripts/outlook_cli/api_gapfill.js [--since YYYY-MM-DD] [--dry-run]`: 内部APIで受信/送信の取りこぼしを `parsed_emails.jsonl` に追記。重複は message_id(= Exchange Id、syncと同値)で除く。既定は最新日付の2日前から。2回目の実行は0件追加で冪等を確認。初回実行で SentItems の欠け2件を補った(Inboxは欠け0)。
- 同期失敗のWebhook通知が来たら、Claudeが次を実行してよい(ユーザー許可済み。settings.jsonへの個別追記はユーザーが却下したので、既存の `Bash(python3 *)` 許可の範囲で、`cd` を使わず絶対パスで実行する): `python3 ~/OutlookExport/sync_power_automate_export.py` / `python3 ~/CalendarExport/sync_calendar_export.py`（どちらもcwd不問で動作確認済み 2026-11-03）。通知はTeamsに届くので、Claudeが自動で受け取るわけではない。ユーザーが通知文を貼る/指示したときに実行する。
- 実行後は、syncが失敗していたら `outlook_email_sync_onedrive_deadlock_20260902` の原因(OneDriveのdeadlock)を疑い、`api_gapfill.js` で補う。

## 通知前の自己修復(2026-11-03、メール同期のみ)
- `sync_power_automate_export.py` に `run_api_gapfill()` を追加(変更前は `sync_power_automate_export_bak_20261103.py`)。「2時間以上同じファイルを読めず停止」と判定した時点で、ERRORを出す前に `api_gapfill.js` を実行し、成功したらERRORは出さず `email_sync_health.md` に done を記録する。失敗したときだけ従来どおりERROR→WebhookAutoFixへ。
- 前提: そのMacで会社用ブラウザ(個人Mac=9231、会社Mac=9226)が起動していてOutlookにログイン済みであること。
- カレンダー同期も同様に対応済み(2026-11-03): `~/Scripts/outlook_cli/api_calendar_gapfill.js [--past 30] [--future 365] [--dry-run]` が `/api/v2.0/me/calendarview` で予定を読み、`calendar_events.json` に未登録idの追加と、API側が新しい予定の更新だけを行う(行の形式は既存CSV列に合わせてある。1052件のidが既存と全件一致を確認)。`sync_calendar_export.py` は停止判定時にERRORを保留し、通常の同期が終わった後(`finish_heal()`)に補完を実行、失敗したときだけ `alert_stale()` でERRORを送る。変更前は `sync_calendar_export_bak_20261103.py`。補完成功でERROR通知0件・失敗でERROR 1件をモックで確認。
- 注意: 通常のスナップショット同期はidで上書きするため、API補完で更新した予定が、より古いスナップショットで一時的に巻き戻ることがある(次の新しいスナップショットで直る)。
