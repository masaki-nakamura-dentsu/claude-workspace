# webhook_autofix 2026-11-26 ChatGBCクレデン(weekly_credential_update.sh、会社Mac)
Status: waiting_user
- 通知: チャネルのファイル一覧取得で403(08:30)。2026-W48分は未実施(last_run=W47)。
- 確認: 08:25にMac再起動。08:32にteamsdaemonが9226を起動し直した後も、SharePoint(GBCarekoko)はMicrosoftサインイン画面へ転送、REST 403=ログイン切れ。
- 対応: スクリプト変更なし、再実行なし(ログインはユーザー操作)。
- 残: 9226でSharePointにサインイン → weekly_credential_update.sh を引数なしで実行(放置でも翌平日8:30に自動実行)。9:00台のSFパイプラインも同じブラウザなので影響の可能性。
