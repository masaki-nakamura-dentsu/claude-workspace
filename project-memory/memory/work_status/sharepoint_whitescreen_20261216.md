# SharePoint Growth-Insights ページ白画面調査 (2026-12-16)
- 9233(dentsu.comプロファイル)でCDP新規タブから開くと正常表示(タイトルClient Health、本文あり)。再現せず。
- リダイレクト: Authenticate.aspx→login.microsoftonline→戻り、正常。JS例外(sp-pages-assembly Uncaught in promise)は出るが表示は崩れない。
- 結論: サイト/権限側ではなくユーザーのブラウザ側(キャッシュ・拡張・複数アカウント・Teams内表示)の可能性。
Status: done
