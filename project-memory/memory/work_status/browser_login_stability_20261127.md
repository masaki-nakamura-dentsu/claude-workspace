# 会社Mac 作業ブラウザの固定とログイン維持
## 2026-11-27 09:50
- 依頼: [[feedback_keep_browser_login_stable]]
- 調査: aiconはプロファイル2つ+ポート混在。aicon(9228)は起動時設定が未引き継ぎ(値5)。ESTSAUTH/Okta idxは終了で消える種類のCookie。9226で login.microsoftonline.com が「保存しない」登録(2025-06)。
- 対応: ~/MorningLogin/check.js 更新([[morning_login_check]])、4ブラウザの起動時設定を変更、[[browser_account_routing]] を固定表に更新。
- 本人作業: 9230(Gmail/TimeTree)と9226 Salesforceのログイン、9226の「保存しない」解除。
- 次: 11/30朝の ~/MorningLogin/log.txt でログイン維持を確認。
Status: done

## 追記
- 本人依頼で9226のウィンドウを前面表示(Salesforceタブ)。ログインと「保存しない」解除は本人作業。
Status: done

## 追記2 (11/27)
- 本人「保存しない」が見当たらない。原因: 9226はChrome本体へのGoogleアカウントのログインが 11/26 08:27 から保留(signin_pending)。そのためアカウント側の保存パスワード96件と「保存しない」14件(login.microsoftonline.com含む)が画面に出ない(UIは0件)。データは `Default/Login Data For Account` に残っている。
- chrome://settings/people を前面表示。本人作業: 「Chrome にログイン」→ chrome://password-manager/settings 下部「不承認のサイトとアプリ」で login.microsoftonline.com を×。
- 終了後に件数(UIで保存/不承認)を確認する。
Status: waiting_user

## 追記3 (11/27)
- 9226: 本人がChromeにログイン → 画面の保存パスワード83件表示(ファイル96件)、「保存しない」は14件→0件(ファイル上も0。microsoftonlineなし)。
- 9230(maxakisan): 同じくChromeログイン保留で画面0件(ファイル上 保存1265/不承認91)。chrome://settings/people を前面表示、本人ログイン待ち。
- 9232: 画面1件・Chromeアカウント未登録(元から)。aiconは今9228で起動中(次のMac起動から9229)。
Status: waiting_user

## 追記4 (11/27)
- 9230ログイン完了: 画面の保存パスワード1030件/不承認91件、保留解除。9226も83件表示を維持。
- 注意: `chrome://password-manager/settings` から件数を取ると0になることがある。`/passwords` で取る。
- 残: 11/30朝の ~/MorningLogin/log.txt でサイトのログイン維持を確認。
Status: done (11/30のログ確認は次回)

## 追記5 (11/30) 保存パスワード消失の対策
- 依頼: 保存パスワードがなくならないように。9230が1266→0件。
- 実施: 控え退避、guard.js+1時間ごとのlaunchd、check.js差し替え、9230の chrome://settings/people を前面表示。詳細 [[morning_login_check]]。
- 次: 本人が9230のChromeにログイン → 件数確認 → 端末側への複製の可否確認。9226のログイン保留と接続タイムアウト。
Status: waiting_user

## 追記6 (11/30 08:43)
- 9230復元・端末側へ複製・再起動確認済み。9226は chrome://settings/people を前面表示、本人ログイン待ち。
Status: waiting_user

## 追記7 (11/30 08:45)
- 9226正常を確認、guardの誤検知を修正。残: 9226の端末側複製(要否を本人に確認中)、9226のplaywright接続タイムアウト。
Status: waiting_user
