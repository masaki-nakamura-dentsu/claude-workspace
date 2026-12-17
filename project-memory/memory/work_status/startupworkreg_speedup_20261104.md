---
name: startupworkreg-speedup-20261104
description: 会社Mac起動時のTeams始業ボタン自動押下が遅れる/失敗する問題の原因と修正(2026-11-04)
metadata:
  type: project
---
Status: done(実機の翌朝確認待ち)

**原因**: 共有ボットブラウザ(9226)のTeamsに (1)「Refresh now」モーダルが残り全クリックをブロック (2) 左レールにTeamsタブが無く、Chat→「Channels」フィルタを押さないと `1-1. 出退勤報告用` のtreeitemが出ない。10/30・11/2・11/4は全リトライ失敗→手動。
**修正**: `~/StartupWorkReg/teams_start.js` にRefresh処理＋Chat→Channelsクリックを追加。`run.sh` はネットワーク待ち3秒間隔、9226起動待ちをポーリング、リトライ20秒間隔×最大180回(約60分)に。バックアップ `*.bak_20261104`。
**How to apply**: 失敗時は `logs/run_日付.log` を見る。11/4はsmtkin_step(スマート勤務登録)が走る前にrun.shを止めたため未実行。
Status: waiting-user
Status: done (ユーザーが11/2を自分で最終修正。外出先始業の移動=勤務時間ルールをmemory追記)
