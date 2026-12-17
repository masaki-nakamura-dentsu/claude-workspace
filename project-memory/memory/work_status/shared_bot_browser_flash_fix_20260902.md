# 共有ボットブラウザ(会社Mac, port 9226)の一瞬表示バグ修正

## 2026-09-02T00:00:00+09:00
Status: done
What: ユーザーから「Chromeが実行時に一瞬大きくなってまた小さくなる」と報告。検証の結果、原因は`context.new_page()`実行時にCDPのwindowStateが自動的にminimized→normalへ復元される既知の挙動で、かつウィンドウの位置(left/top)がこれまで画面内(0,38)に置かれたままだったため、この一瞬のnormal復元が画面上に見えてしまっていたと判明。対策として(1)稼働中の共有ブラウザのウィンドウ位置を画面外(-1095,-1055付近)へ恒久移動、(2)teams_daemon.py・cas_download.py・download_all_reports.py・outlook_cli/lib.js(teams_cli/outlook_cli共有、d14461/個人Mac両対応)のChrome起動コマンドに`--window-position=-2500,-2500`を追加し次回プロセス再起動時も画面外配置になるよう修正。検証用の一時jsファイルは削除済み。
Next: —

## 2026-09-02T11:35:00+09:00
Status: done
What: ユーザーから「まだ大きくなる」と再報告。追加検証で、(1)会社Macがマルチディスプレイ環境(内蔵Retina+外部1920x1080)のため、CDPのオフスクリーン座標指定がOS側でクランプされ確実に画面外にできていなかった、(2)そもそも`windowState: minimized`はnew_page()のたびにmacOSのDock最小化/復元アニメーション(genie)を誘発し、これは最終位置が画面外でもDockアイコンから画面を横切る形で見えてしまう、という2つの根本原因を特定。対応: (a) teams_daemon.py/cas_download.py/download_all_reports.pyの該当関数を「minimizedを使わずnormal状態のまま画面外に位置固定」する方式に変更、(b) ユーザー提案どおりmacOS全体のウィンドウアニメーションを無効化(`defaults write -g NSAutomaticWindowAnimationsEnabled -bool false`、事前承認済み)。また検証中に自作テストスクリプトが誤って`browser.close()`を呼び共有ブラウザ接続に影響、teams_daemon.pyに一時エラーが発生 → daemon再起動で復旧(既存Teamsタブ再利用のため再ログイン不要)。詳細はshared_bot_browser.mdに記録。
Next: 次回何らかの自動化が動いた際に実際にフラッシュが解消されたかユーザーに確認してもらう。

## 2026-09-02T12:10:00+09:00
Status: done
What: normal+画面外方式に変更した直後の定期実行(11:15)でSalesforceダウンロードが8件とも失敗。当初「occludedウィンドウのレンダリングスロットリング」が原因と判断しminimized方式に戻したが、その後の調査で真因はSalesforceが新たにパスキー確認を要求していたこと(セッション認証待ち)と判明。ユーザーがパスキーログインを完了後、minimized方式のまま再実行し8/8件成功。そのため実際にはnormal+off-screen方式が本当に問題だったのか未検証のまま。現状はminimized方式+アニメーション無効化の組み合わせで安定稼働中。ダウンロード完了後、パスキー確認のため画面上に表示したウィンドウをminimizeし忘れ、ユーザーから「邪魔になっている」と指摘 → 即座にminimize対応。一時停止していた7つの自動化ジョブ(teams_daemon等)も再開済み。shared_bot_browser.mdに全経緯と教訓を記録済み。
Next: 実運用でウィンドウのチラつきが実害あるレベルか、ユーザーの様子を見て判断。あれば追加対策を検討。

## 2026-09-02T17:10:00+09:00
Status: done
What: ユーザーから「まだ最小化/通常表示の繰り返しが止まらない、邪魔」と再報告。調査の結果、真因は`~/Scripts/outlook_cli/lib.js`(Outlook関連自動化全般が使う共通ライブラリ)にウィンドウ位置調整処理が一切なかったこと。これを使うスクリプト(受発注設定リストダウンロード等)は実行中ずっとウィンドウが画面内に居座る仕組みだった。teams_daemon等の3ファイルより影響が大きい(実行時間が長く、launchd管理外のトリガーもある)。lib.jsのconnect()に画面外配置処理を追加し、これを使う全スクリプトに自動適用されるよう修正。また3ファイル(teams_daemon.py, cas_download.py, download_all_reports.py)もminimized方式からnormal+画面外方式に再度戻した(ユーザー指示、アニメーション無効化だけでは不十分と確認されたため)。ブラウザに16個の孤立タブ蓄積を発見したが、実行中プロセスがあったため未清掃(次回アイドル時に対応)。shared_bot_browser.mdに詳細記録済み。
Next: 孤立タブの清掃。しばらく様子を見て、まだチラつきが起きるスクリプトがないか確認。

## 2026-09-02T17:20:00+09:00
Status: done
What: ユーザーから作業終了の指示。セッション終了時点で最終確認: 共有ブラウザウィンドウは画面外(left:-2970)・normal状態で安定、孤立タブは16→6に減少(他プロセスの実行により自然に整理された模様)。また、download_all_reports.pyが他セッション/プロセスにより独立して更新されており、Salesforceの本人確認方式がメールコード方式からSalesforce Authenticator(iPhoneへのpush通知承認)方式に切り替わっていた(dentsu側セキュリティ要件変更に対応、今回のセッションで直接手を入れたfocus/off-screen保護は維持されたまま)。全ての変更内容はshared_bot_browser.mdに記録済み。
Next: なし(タスク完了)。次回このプロジェクトを開いた際は孤立タブ数を再確認。
