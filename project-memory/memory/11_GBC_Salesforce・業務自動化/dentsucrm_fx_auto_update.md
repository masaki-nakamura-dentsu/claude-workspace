---
name: dentsucrm_fx_auto_update
description: DentsuCRM_GBCの為替マスタ自動更新(launchd平日8:05、Web取得)のパラメータと前提
metadata:
  type: project
---
為替マスタをWebの最新レートで自動更新する(2026-11-19、本人依頼)。
- 取得元: open.er-api.com(対JPY、curl経由。nodeのfetchは社内プロキシで失敗)。更新対象: 為替マスタに登録済みの全通貨(18)の「当月」行(Title=通貨_YYYYMM)をupsert。過去月は変更しない。
- 実行: launchd `jp.dentsu.dentsucrm.updatefx`、平日8:05、scripts/update_fx_job.sh→update_fx.js。9228(aicon)停止/ログイン切れはTeams ERROR通知。ログ ~/Library/Logs/dentsucrm_update_fx.log。会社Mac(d14461)のみ。
**Why:** Power Automate HTTPはPremium(有料)のためMac側で実施。月別見込のレートはフロー③が「該当月以前の最新」を設定する。
**How to apply:** レートが空/古いと言われたらまずログと9228ログインを確認。MUFG公表値に切り替える場合は取得元を差し替え。関連 [[overseas_office_ms365_crm_design]]。

2026-12-01: 接続先を9228→9229に変更。社内PACプロキシでcurlがつながらないため、レート取得もブラウザ経由にした。9229が起動・ログインしていないと失敗する。

**2026-12-01追記:** 会社Macのaicon用ブラウザは9229(上の「9228」は旧値。update_fx.js / update_fx_job.sh は9229に更新済み)。レート取得は curl ではなくブラウザ経由(上の「curl経由」も旧値)。通知件名は固定なので、原因は先にログで確認する。
