---
name: feedback_keep_browser_login_stable
description: 会社Macの作業ブラウザはアカウントごとに固定し、保存パスワードとログインを失わせない(1日に何度もログインさせない)
metadata:
  type: feedback
---
2026-11-27指示: aicon・globalq・masaki.nakamura・gmail の開くブラウザは固定。保存パスワードが消えないようにチェックする。接続がなるべく切れないようにする。

**Why:** 毎日違うブラウザが開いて保存したパスワードが無いように見え、1日に何度もログインするのがストレス。

**How to apply:** [[browser_account_routing]] の4組以外で起動しない。ログイン済みのChromeを不要に終了・再起動しない、ウィンドウの最後のタブを閉じない、作業ブラウザのプロファイルを `launch_persistent_context` で開かない(テスト用の鍵になり保存情報が読めなくなる恐れ)。仕組みは [[morning_login_check]]。

**2026-11-27 判明**: 「保存パスワードが無い/項目が無い」ときは、まずそのChrome本体のGoogleアカウントのログインを確認する(`chrome://settings/people` が「Chrome にログイン」表示、Preferencesの `signin.signin_pending_start_time`)。9226は11/26 08:27から保留で、`Login Data For Account` の96件が画面に出なかった。ファイル上の件数(朝の控え)は減らないので、件数監視では気づけない。
