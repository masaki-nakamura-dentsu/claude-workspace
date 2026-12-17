---
name: morning_login_check
description: 会社Mac起動時にログインが必要なブラウザ(9226/9232)を自動で画面に出す仕組み(場所・対象サイト・時間設定)
metadata:
  type: project
---
2026-11-26設定。会社Mac launchd `com.nakamura.morninglogin`(RunAtLoad=起動/サインイン時) → `~/MorningLogin/check.js`、ログ `~/MorningLogin/log.txt`。
- 9226: Teams/Outlook/SharePoint(GBCarekoko)/Salesforce/Power BI/ChatGPT。9232: Viva Engage/SharePoint(globalonedentsu)。
- ウィンドウを画面に出し「朝のログイン確認」一覧を表示。未ログインがあれば `[WAIT] 朝ログイン`。全部✅の状態が5分続くか30分経過で画面外へ戻し確認タブを閉じる。
- 判定だけ: `NO_SHOW=1 node check.js`。対象追加はスクリプト先頭の BROWSERS。aicon(9229)・個人(9230)は対象外(要望があれば追加)。

**2026-11-26 ユーザー要望・反映済み**: 一覧はブラウザ(アカウント)ごとに1枚。サービス名はリンクで、押すとそのアカウントのブラウザでサインイン画面へ直接進む(ログイン済みならサービスが開く)。ChatGPTは `/auth/login`、Power BIは `?noSignUpCheck=1`(トップURLだとログイン画面で止まらないため)。対象を足すときは `[名前, 確認URL, サインインURL]`。動作テストは `OFFSCREEN=1 node check.js`(通知なし・90秒で終了、一覧は起動後40〜50秒で出る)。変更前 `check.js.bak_20261126_links`。
未確認: Mac再起動時の自動起動、未ログイン状態からのリンク操作。

関連 [[browser_account_routing]] [[automation_schedule_overview]]

**2026-11-27 変更**(旧版 `check.js.bak_20261127`): 対象に aicon(9229)・個人Gmail(9230)を追加(上の「対象外」は解消)。ポートとプロファイルの組み合わせが違えば使わず記録。ウィンドウ0枚のChromeは開き直して接続。各ブラウザを「前回開いていたページを開く」に設定(終了で消えるログインCookie対策、サーバー側の期限切れは防げない。11/09にaicon-botでは効かなかった記録あり)。保存パスワードは `~/MorningLogin/password_backup/日付/ポート/` に控え(30日分)、件数が減ったら `[WAIT] 保存パスワード減少`。
未確認: 再起動後にログインが保たれるか(次回 11/30 の朝のログで確認する)、4ブラウザ分の一覧の画面表示。

**2026-11-30 保存パスワード消失(9230)と対策**: 9230の `Login Data For Account` 1265件→0件。ChromeがGoogleアカウントからサインアウト(account_info空)し、アカウント側の保管分が端末から消えた。切り替わりは11/27 19:34(朝ログイン確認が起動し直した直後)。原因は未特定。Googleアカウント側には残っているはず(再ログイン後に件数で確認する)。
- 対策: `~/MorningLogin/guard.js`(check.jsからも呼ぶ)+ launchd `com.nakamura.passwordguard`(1時間ごと、ログ `guard_log.txt`)。最多件数の版は `password_keep/ポート/`(自動削除なし)、減る前の控えは `password_keep/20261127_9230_before_loss/`。減少・サインアウト・ログイン保留を1日1回通知。変更前 `check.js.bak_20261130`。
- 提案中(本人の返事待ち): 復元後に端末側の保管(`Login Data`)にも複製し、サインアウトしても消えないようにする(9230を一度閉じる)。
- 未解決: 11/30朝は4ブラウザとも connectOverCDP がタイムアウト。その後 9229/9230/9232 は接続可、9226は不可のまま。

**2026-11-30 08:43 9230は復元・端末側へ複製済み(本人承認)**: 本人がChromeに再ログイン→保存1268・不承認91が復元。9230を閉じて `Login Data For Account` を `Login Data` へ複製(sync_*テーブルは空にした)。再起動後の画面は1032件(端末+アカウント1020、アカウントのみ12)、サインイン維持。複製前は `password_keep/20261130_9230_before_copy/`。上の「提案中」は解決。複製は自動更新されない。Chromeの「アカウントに移行/保存」の案内を押すと端末側が移される恐れがあるので押さない。9226への複製は未承認(ログイン後に聞く)。

**2026-11-30 08:45 9226**: 本人確認+画面83件でログイン正常。`signin_pending_start_time` は再ログイン後も残るので、guard.jsは `REFRESH_TOKEN_RECEIVED` がそれより新しければ解消済みと判定する(11/27の「保留の見分け方」はこの条件込みで使う)。playwrightの接続は9226だけ失敗(生のCDP WebSocketは使える)。

**2026-12-15 追加**(変更前 `check.js.bak_20261215`): aicon(9229)の確認サイトに `Teams(aicon)` と `MarkLines` を追加。経緯=再起動後にaiconのTeamsだけ再認証待ち(「パスワードで確認する」)になり、自動車ニュースが送れなかった(従来はPower AutomateとSharePointのみ確認で検知できず)。判定はURLがログイン系にリダイレクトされるか。確認は起動時のみ=日中に切れた場合は検知できない(その場合は run_daily の送信失敗ERROR通知)。

**2026-12-17 aicon・gmailの自動復元(本人指示「毎回戻す」)**: `~/MorningLogin/restore.py` をcheck.jsが9229/9230の起動直前に呼び、`restore_source/<port>/Login Data` の不足分を `Default/Login Data` に追加(削除・上書きなし)。起動中ならスキップ。gmailは戻し元が新規保存分も取り込む。**aicon自身の保存は4件**。旧控えの1268件はgmailと同一、12/15・12/17の約95件はd.co.jpと同一のためaiconには戻さない(本人確定 2026-12-17)。`password_keep/9229_gmailと同内容_20261217/` に退避。guard.jsは起動後に実行。
