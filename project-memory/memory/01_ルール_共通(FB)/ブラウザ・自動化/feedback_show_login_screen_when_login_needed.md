---
name: feedback_show_login_screen_when_login_needed
description: ログインが必要な場面では、ログイン画面のタブを前面に出してよい（常時許可。フォーカス奪取禁止の例外）
metadata:
  type: feedback
---
セッション切れ等でユーザーのログインが必要なときは、ログイン画面のタブを前面表示（CDP `/json/activate/<id>` ＋ アプリactivate）してユーザーに見せてよい。2026-11-15、freee会計のセッション切れで本人が明示許可。個人Mac・会社Mac共通、今後のすべてのログイン場面に適用。

**Why:** ログイン画面が裏にあると本人が気づけず、待ち時間が延びる。
**How to apply:** ログイン待ちになったら、該当アカウントのブラウザ([[browser_account_routing]])のログインタブを前面に出し、Teams通知[WAIT]も送る。ログイン以外の作業ではこれまで通りフォーカスを奪わない。関連: [[freee_accounting_internal_api_registration]]
