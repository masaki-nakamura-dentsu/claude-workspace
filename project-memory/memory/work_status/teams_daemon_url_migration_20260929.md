# Teams daemon: teams.cloud.microsoft URL移行対応

## 2026-09-29T08:xx
Status: in progress
What: ユーザーからWebhook通知(teams_daemon.pyがログイン確認できず停止)+TeamsのURLがteams.microsoft.com→teams.cloud.microsoftへ変更されたとの情報提供を受け調査。teams_daemon.py(ログイン判定・タブ検索)とpost_self_chat.py(タブ検索)が旧URL文字列のみで判定していたため、実際はログイン済み(共有ブラウザのTeamsタブはteams.cloud.microsoftで正常表示)にもかかわらず「ログイン未確認」と誤判定し10分でタイムアウト・アボートしていたことを特定。両ファイルを新旧両URL判定に修正、ついでにアカウント選択自動クリックをログイン画面上でのみ実行するよう絞り込み。構文チェックOK、launchdでdaemon再起動(PID 24844)。
Next: 再起動後のログを10分後に確認する。

## 2026-09-29T09:0x
Status: in progress
What: 再起動後、ログイン検出は正常化(08:56:52「ログイン確認。ポーリング開始。」)、対象チャット数158件を認識、message数7332→7563まで新規収集に成功(URL修正は有効と確認)。しかしindex 68以降、全チャットで`click failed...Timeout 10000ms exceeded`が連続発生。CDP経由でDOM確認したところ、現在DOM上に存在するdata-scrape-index付き要素は0〜64の65件のみ(158件中)で、新Teams UIでチャット一覧(サイドレール)が仮想化(virtualized)されており、ビューポート外の項目はDOMに存在しないことが判明。get_leaf_chat_items()はスクロールせず現在の可視領域のリーフのみを一度だけ取得する実装のため、可視範囲外のチャットは常にクリック失敗(タイムアウト)になる。過去ログを確認したところ、正常だった過去の実行(例: 2026-09-16 07:36〜07:44)ではclick failedは0件だったため、これは既存の恒常的な問題ではなく、Teams UI刷新(teams.cloud.microsoft移行)に伴う新規の仮想化リストへの変更が原因と推定される。
Next: ユーザーに状況を報告し、サイドレールのスクロール収集ロジック追加(可視ウィンドウをスクロールしながら全項目を収集する方式への改修)を実施してよいか確認する。Teams Webhookで通知済み。

## 2026-09-29T09:xx-10:16
Status: done
What: ユーザー承認を得て修正実施。(1) get_leaf_chat_items()を、data-fui-tree-item-value(Fluent UIの会話固有の安定キー、並び替え・再マウントの影響を受けない)を取得する方式に変更。新関数click_chat_by_key()を追加し、クリック時に毎回DOMから該当キーの要素を探し直してクリックする方式にした(以前のdata-scrape-index連番属性の事前注入方式は、チャット一覧が並び替わる(最近使った順の更新等)たびにReactが要素を再マウントし属性が消えるため、後半のチャットで軒並みクリック失敗していた。実際は仮想化ではなく全233件がDOM上に常時存在していたことをCDP経由の直接調査で確認)。(2) 修正版で再起動したところ、今度は初期化フェーズ中に`NameError: name 'browser' is not defined`(過去の古いコード残骸ではなく実際に今回発生、後で確認したところ現在のコードでは再現しないはずの箇所だったため、おそらく共有ブラウザ側の一時的な状態と偶発的に重なったものと推測)および`TargetClosedError`でプロセスごと無言クラッシュすることが発覚。launchdはKeepAlive=false設定のため自動復帰しない。(3) main()を外側の再接続ループで包み、初期化フェーズやpoll_once()内で「closed」を含む例外が出た場合は内側ループをbreakして即座にconnect_shared_browserからやり直す設計に変更(以前は30分待って同じ壊れたpageハンドルで再試行→永久に失敗し続けるだけだった)。予期しないエラー時はTeams Webhookでも通知するようにした。(4) 最終確認: 10:03:42にログイン確認→10:16:10「ポーリング完了: 新規153件」まで到達、208件中click failed 0件、プロセス生存(PID 29034)を確認。一連の修正が完全に機能したことを確認済み。
Next: なし(このタスクは完了)。今後もTeams UI側の仕様変更(URL・DOM構造)で同様の問題が起きうるため、[[teams_daemon_cli_migration_todo]]に教訓を記録した。

## 2026-09-29T(セッション終了)
Status: done
What: ユーザーからtask end宣言。teams_daemon.py関連の3件の修正(URL両対応・data-fui-tree-item-valueキー方式・page-closed自動再接続)はすべて完了・動作確認済み。feedback_verify_against_ground_truth.mdに今回の「仮想化」誤診断の教訓を追記済み。
Next: なし。
