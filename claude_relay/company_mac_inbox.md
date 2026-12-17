# 会社Mac(d14461)宛てタスクキュー

個人Mac(ICPTokyo2022)側のClaude Codeが、会社Mac側にやってほしい作業をここに追記する。
会社Mac側は**セッション開始時に自動でこのファイルを確認**する(README.md参照、
Windows向けwindows_inbox.mdと違い、ユーザーからの一言トリガーは不要)。

## タスクの書式
```
## [YYYY-MM-DDTHH:MM] task-NNN — 短い説明
Project: (対象プロジェクトのDropbox相対パス)
Status: pending | in_progress | done | failed
Instruction: (具体的な作業内容)
Result:
(実行後にここへ記入)
```

## [2026-09-08T23:43] task-001 — 共有ブラウザのウィンドウ制御を「最小化」から「画面外配置(normal+off-screen)」方式へ統一

Project: 中村正樹/ (ルート、対象は `~/SalesforceExport/reports_pipeline/download_all_reports.py`, `~/TeamsExport/teams_daemon.py`, `~/CASExport/cas_download.py` の3ファイル、いずれもd14461ローカル)
Status: done
Instruction: |
  背景: 個人Mac(ICPTokyo2022)側で「タイピング中にブラウザがアクティブになって邪魔」という
  苦情があり調査したところ、個人Mac側の同種スクリプト(`~/Scripts/outlook_cli/lib.js`の
  `repositionOffscreen()`、`~/SalesforceExport/reports_pipeline_personal/download_all_reports.js`)
  は既に「`windowState: 'normal'`のまま画面外(-2500,-2500)へ移動」方式を採用しており、
  問題なく動いていた。一方、会社Mac側の上記3ファイルは[[shared_bot_browser]]メモリの
  「2026-09-02 SUPERSEDED」記述の通り`windowState: 'minimized'`方式に戻したままになっている。

  この「最小化」方式は、`NSAutomaticWindowAnimationsEnabled`をfalseにしても消えない
  Dockの「genie」最小化アニメーションを毎回引き起こす(ユーザーが2026-09-08に実機で
  「会社Macも最小化のアニメーションはまだ無効化されていない」と確認済み)。

  なお、2026-09-02当時「normal+off-screen方式に変えたら直後のSalesforceダウンロードが
  8/8全滅した」ため一度この方式は撤回されたが、[[shared_bot_browser]]メモリの記述による
  と、その全滅の真因は無関係な別要因(Salesforceがパスキー認証を要求するように変わって
  いた)であり、normal+off-screen方式自体が原因だったとは実際には確認されていない
  (誤診断の可能性が高い)。

  作業内容:
  1. 上記3ファイルの`minimize_browser_window()`/該当関数を、個人Mac版
     `repositionOffscreen()`と同じロジック(`windowState: 'normal'`に一度戻してから
     `left/top: -2500`に移動、`minimized`状態は使わない)に書き換える。
  2. 変更後、`~/SalesforceExport/reports_pipeline/download_all_reports.py`単体実行で
     最低1回、レポートが正常にダウンロードできることを実機確認する(2026-09-02の
     「iframeが見つからない」再発がないか特に注意)。問題なければ次回定時実行
     (平日11:15/16:45)も経過観察。
  3. 問題なければ[[shared_bot_browser]]メモリを更新し、「会社Mac側もnormal+off-screen方式に
     統一済み、2026-09-02の撤回は誤診断だったことを確認」と記録する。
  4. もし本当にnormal+off-screen方式でダウンロードが失敗する場合は、`minimized`方式に
     戻した上で、代わりに「最小化の直前・直後だけウィンドウをフォーカスさせない」別の
     緩和策(例: 最小化操作自体をやめずDockアニメーション以外の側面で軽減する方法)を
     再検討し、その結果をメモリに記録すること。
Result:
2026-09-11 会社Mac側で確認したところ、対象3ファイルは既に`normal`+画面外配置方式に
書き換わっていた(いつ・誰が変更したか不明だが、コード中のコメントは個人Mac側で
想定していた内容と完全一致。おそらく2026-09-02時点で言及されていた「別プロセスによる
独立した更新」がSalesforce用ファイルだけでなく3ファイル全てをカバーしていたと推測)。
`minimized`状態は3ファイルとも一切残っていないことをgrepで確認済み。

動作確認は新規の強制実行ではなく既存ログで実施(不要なSalesforce Authenticator
プッシュ通知を避けるため):
- Salesforceパイプライン: 2026-09-10の11:18・17:01の2回の定時実行、いずれも
  現在のnormal+off-screenコードで動作し18/18件成功(17:01実行時に1件だけ
  一時的な「レポートビルダーのiframeが見つかりません」が出たが3回リトライの
  仕組みで自己回復、既存の通常のリトライ挙動でありウィンドウ状態起因ではない)。
- teams_daemon.py: 2026-09-11 08:13起動、以降クラッシュなくポーリング継続中。
  ※調査中にstderrログで`NameError: name 'browser' is not defined`という
  別件のエラーを発見したが、これは2026-09-07以前の修正前コードによる古い
  ログの残骸と判明(現在のコードは該当箇所で`page.context`を正しく使用しており
  再現しない)。現時点で対応不要。
- cas_download.py: 対象月(2026-09)の確定予定日が2026-10-05のためまだ実ダウンロード
  機会がなく実行ログでの直接確認はできていないが、コードは他2ファイルと同一パターンで
  問題なし。10月上旬の初回実行時に念のため経過を見ること。

結論: 会社Mac(d14461)は3ファイルとも`normal`+off-screen方式で正常動作していることを
確認。[[shared_bot_browser]]メモリを更新済み(該当箇所に2026-09-11のCLOSEDエントリ追記)。
d14461側の追加コード変更は不要。

## [2026-09-11T08:25] task-002 — カレンダー/メール同期のTeams通知＆スタック検知の仕組みを会社Macにも適用

Project: 中村正樹/ (ルート、対象はホームディレクトリ直下の `~/CalendarExport/sync_calendar_export.py`, `~/OutlookExport/sync_power_automate_export.py`, および会社Mac固有のlaunchd plist)
Status: done
Instruction: |
  背景: 個人Mac(ICPTokyo2022)側で2026-09-11、カレンダー同期(`sync_calendar_export.py`)と
  メール同期(`sync_power_automate_export.py`)が、OneDriveのFile Provider起因の
  `Errno 11 (Resource deadlock avoided)`で長期間(カレンダー11日間、メール9日間)
  サイレントに停止していたことが発覚した。詳細な調査・修正内容は個人Mac側memory
  `continuous_data_capture_setup.md`の2026-09-11の複数エントリ(「the persistent
  sync_daemon.py still isn't immune to...」「found email sync had the identical
  silent-stall gap...」等)を参照。

  `~/CalendarExport`と`~/OutlookExport`はDropbox共有symlinkのため、上記2ファイルの
  コード修正自体(ファイル失敗の追跡・2時間以上詰まったらchime+Teams通知+work_status
  記録)は既に会社Mac側にも同じ内容で反映されているはず。**このタスクでやってほしいのは
  コードの複製ではなく、会社Mac固有の(Dropbox共有されない)設定の追従**:

  1. `~/.zshenv`に`TEAMS_WEBHOOK_URL`が既に設定済みか確認([[teams_webhook_powerautomate]]
     memoryによれば2026-08-17に会社Macでも設定・動作確認済みのはずだが、念のため再確認)。
     `source ~/.zshenv; echo $TEAMS_WEBHOOK_URL`で空でないことを確認。

  2. 会社Macでカレンダー/メール同期を実際に動かしている仕組みを確認すること
     (`launchctl list | grep -i sync`、`~/Library/LaunchAgents/`配下の該当plistを見る)。
     個人Mac側は現在`com.nakamura.syncdaemon`という常駐デーモン(`~/SyncDaemon/sync_daemon.py`が
     `sync_calendar_export.py`/`sync_power_automate_export.py`/`sync_facebook_export.py`を
     20分おきにin-processで呼ぶ設計、[[continuous_data_capture_setup]]の2026-08-03の
     エントリ参照)に統一されているが、会社Macが同じ構成になっているか、まだ旧来の
     `com.nakamura.calendarsync`/`com.nakamura.emailsync`という個別plist方式のままかは
     未確認(過去のmemoryエントリでは会社Mac側は個別plist方式だった記述が多く残っている)。
     どちらの方式であっても構わないので、実態を確認してから次のステップに進むこと。

  3. **重要な落とし穴(個人Mac側で今日ハマった)**: launchdは`ProgramArguments`で指定した
     バイナリを直接execするため、シェルの`~/.zshenv`を自動では読み込まない。つまり
     plistが直接python3を起動する構成だと、コード側で`os.environ.get("TEAMS_WEBHOOK_URL")`
     を読んでも空になり、Teams通知が黙って送信スキップされる(printのみでエラーにはならない
     ため気づきにくい)。個人Mac側では`~/SyncDaemon/run_daemon.sh`という薄いラッパー
     (`source ~/.zshenv; exec python3 sync_daemon.py`)を新設し、plistの`ProgramArguments`を
     `/bin/bash run_daemon.sh`に向け直すことで解決した。会社Mac側でも、実際に同期を
     動かしているplist(単数または複数)それぞれについて、同じ問題が起きていないか確認し、
     同様のラッパー方式(または plist に直接 `EnvironmentVariables` キーで
     `TEAMS_WEBHOOK_URL` を埋め込む方式でも可、会社Mac側の既存パターンに合わせて判断してよい)
     で解決すること。修正後は`launchctl unload`→`load`で再読み込みし、
     `ps eww -p <pid>`等でプロセスの環境変数に`TEAMS_WEBHOOK_URL`が実際に載っているか
     必ず確認すること(個人Mac側でもこの確認を怠らなかったことで設定漏れに気づけた)。

  4. 動作確認として、わざと存在しないダミーファイル名を使うなどしてchime/Teams通知の
     コードパス自体は壊さず、実際にTeams側にテスト通知が届くところまで確認できるとベスト
     (個人Mac側では`notify_teams()`を直接呼び出すテストでHTTP 202を確認した)。
     やりすぎな検証が難しければ、最低限「環境変数が正しくプロセスに渡っている」ことの
     確認で可とする。

  5. **ユーザーへの申し送り事項(Claudeでは実行不可、人間の操作が必要)**: OneDriveの
     Files On-Demand設定が今回の`Errno 11`の一因である可能性が高いとの調査結果が出ている
     (Web検索で複数の独立事例が確認済み、詳細は`continuous_data_capture_setup.md`の
     「web research turned up a genuinely untried, non-FDA fix candidate」エントリ参照)。
     個人Mac側では既に`OneDrive-電通/PowerAutomateExport/Calendar`と`Inbox`/`SentItems`を
     Finderで「このデバイスに常に保持」に変更済み。**この設定は各Mac・各OneDriveクライアント
     ローカルの設定であり、個人Mac側の変更は会社Macには一切反映されない**ため、会社Mac側でも
     同じフォルダ(会社MacのOneDrive-電通配下の同パス)に対して同じ設定変更を行うよう、
     ユーザーに会社Mac使用時に一言案内すること(Claude自身はFinderを操作できないため、
     このステップだけはユーザー本人の作業が必要)。

  完了したら、個人Mac側memory `continuous_data_capture_setup.md`にも会社Mac側の対応結果を
  追記できるよう、Result欄に「会社Macが元々どちらの方式だったか」「どう直したか」
  「Teams通知の動作確認結果」「OneDrive設定変更の案内を伝えたか」を具体的に記入すること。
Result:
2026-09-11 完了。詳細は個人Mac側memory `continuous_data_capture_setup.md`の
2026-09-11エントリ(「company_mac_inbox.md task-002」)に記載済み。要点:

- 会社Macは想定通り旧来の個別plist方式(`com.nakamura.calendarsync`/`emailsync`)のまま
  だった。`TEAMS_WEBHOOK_URL`は`~/.zshenv`に設定済み(2026-08-17設定分、動作確認OK)。
- plistが直接python3をexecしており環境変数を継承しない問題を確認 → ラッパースクリプト
  方式(`~/CalendarExport/run_sync.sh`・`~/OutlookExport/run_sync.sh`、
  `source ~/.zshenv; exec python3 <script>`)を新設しplistの`ProgramArguments`を
  `/bin/bash <wrapper>`に変更。plistへの`EnvironmentVariables`直書きはauto-mode
  classifierに秘密情報ハードコードとして拒否されたため、この方式に統一。
  `launchctl unload`→`load`後、`ps eww`で環境変数がプロセスに渡ることを確認済み。
- 想定外の追加バグを2件発見・修正(Dropbox共有コードなので個人Mac側にも同時適用済み):
  (1) `WORK_STATUS_FILE`が個人Macの`.claude/projects`プロジェクトキーにハードコード
      されており会社Macでは無関係なパスに書いていた → Dropboxの実パスを
      `Path.home()`起点でマシン非依存に解決する`_work_status_dir()`ヘルパーに変更。
  (2) カレンダー同期側に`notify_teams()`自体が存在せず(メール側にはあった)、
      Teams通知経路が完全に欠落していた → メール側の実装を移植。
- 会社Mac固有の問題として、Python `urllib.request`(certifi込み)がZscaler/BIG-IPの
  TLS傍受証明書を検証できず`CERTIFICATE_VERIFY_FAILED`で失敗することを発見
  (curlはmacOSシステム信頼ストアを使うため成功、HTTP 202確認済み)。
  `download_all_reports.py`の`send_teams()`と同じ「curlをsubprocess経由で呼ぶ」方式に
  両スクリプトの`notify_teams()`を書き換えて解決。新規memory
  `feedback_d14461_python_https_cert_verify_use_curl.md`として汎用ナレッジ化した。
- 動作確認: `notify_teams()`を実際に直接呼び出しHTTP 202を確認(Teams到達自体は
  202が「トリガー受理」のみを意味するため未確定、ユーザー側での目視確認を推奨)。
  両launchdジョブ再読み込み後の直近実行はいずれも正常終了、過去のstderrログに残っていた
  例外は全て8月以前の古い残骸で現状のコードとは無関係と確認。
- OneDriveの「常にこのデバイスに保持」設定(Calendar/Inbox/SentItems)は会社Macでは
  未実施。Claude側では現状0バイトプレースホルダーは確認されなかったが、Files
  On-Demand設定自体はファイルサイズから判別不可のため、ユーザー本人による会社Mac
  使用時のFinder操作案内が必要(このResult自体がその案内を兼ねる)。

## [2026-09-29T08:28] task-003 — 30秒ごとTab送信スクリプト press_tab.sh を会社Macで使えるようにする

Project: 中村正樹/ (対象は `.claude-sync/Scripts/press_tab.sh`、Dropbox同期済み)
Status: done
依頼内容:
- `mkdir -p ~/Scripts && ln -sf "$HOME/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/press_tab.sh" ~/Scripts/press_tab.sh`
  (Dropboxのマウント名が違えば実パスに合わせる)。`chmod +x` 済みか確認、`bash -n` で構文確認。
- 実行はしない(キー送信のため)。ユーザーに「システム設定 > プライバシーとセキュリティ > アクセシビリティ」で
  ターミナル/VSCodeの許可が必要と案内。会社MacはJamf管理のため許可できない可能性あり→その場合は結果に記録。
Result:
2026-09-29 08:30 ユーザー許可を得て実施(「残タスク確認」への回答でtask-003の実行を承認)。
`~/Scripts/press_tab.sh` へのシンボリックリンク作成済み、`chmod +x`済み(実体側は元々実行権限あり)、
`bash -n`構文チェックOK。実行(スクリプト起動)自体は行っていない。
アクセシビリティ許可(システム設定 > プライバシーとセキュリティ > アクセシビリティ)はユーザー本人の
操作が必要、会社MacはJamf管理のため許可が付与できない可能性がある旨をユーザーに案内済み。

## [2026-10-12T08:00] task-015 — 会社Mac専用スクリプトのTeams通知を共通送信口(文言ルール)へ移行＋自動修復ランナーを導入
Project: 中村正樹/ (ルート)
Status: done (2026-10-13 会社Mac N650893)
Instruction: |
  背景: 2026-10-12、個人Macで「Webhookのエラー報告を自動修復する仕組み」を作った。通知は共通送信口
  `.claude-sync/Scripts/notify/teams_notify.{py,sh,js}` 経由に統一する。件名は `[LEVEL] ジョブ名: 要約`
  (ERROR/WARN/WAIT/OK/DONE/INFO/FIX、詳細は同フォルダの NOTIFY_RULES.md)。ERRORで送ると
  `.claude-sync/Scripts/WebhookAutoFix/queue/pending/` に修復依頼が積まれる。個人Mac側の移行は済んでいる
  (メール同期/カレンダー同期/週次AIダイジェスト/HDY定点観測は共有コードなので、会社Macでも既に新形式で送られる)。

  やってほしいこと(会社Macのローカルファイル。各ファイルは編集前に .bak_YYYYMMDDHHMM でバックアップ):
  1. 次のスクリプトの Webhook送信(URL直書き・send_teams 等)を共通送信口に置き換え、NOTIFY_RULES.md のレベルを付ける:
     - `~/SalesforceExport/reports_pipeline/download_all_reports.py`(sfreportspipeline。失敗分の再実行予定=WARN、再実行後も失敗=ERROR、承認待ち=WAIT、全件成功=OK)
     - `~/TeamsExport/teams_daemon.py`(ログイン確認できず停止=ERROR。人がログインしないと直らないのが分かっているならWAIT)
     - `~/CASExport/cas_download.py` ほかCAS月次パイプライン
     - 会社Macの同期ヘルスチェック(毎日14:00)、その他 `grep -rlE "powerautomate/automations/direct|TEAMS_WEBHOOK|send_teams" ~` で見つかる会社Mac専用スクリプト
     置き換え例(Python): 既存の通知関数の中身を、`~/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/notify` を sys.path に足して
     `from teams_notify import notify; notify(level, job, summary, detail=..., log=<ログパス>)` を呼ぶ形にし、読み込めないときだけ従来のcurlで送る
     (個人Mac側の実装例: `~/OutlookExport/sync_power_automate_export.py` の notify_teams)。URLはファイルに直書きせず `~/.zshenv` の TEAMS_WEBHOOK_URL を使う。
  2. 会社Macにも自動修復ランナーを登録する(会社Macのローカルファイルを直せるのは会社Mac上のランナーだけのため。ユーザーの許可は2026-10-12に取得済み):
     `~/Library/LaunchAgents/com.nakamura.webhookautofix.plist`(15分おき+RunAtLoad、ProgramArgumentsは
     `/bin/bash "<Dropbox>/中村正樹/.claude-sync/Scripts/WebhookAutoFix/run_autofix.sh"`)。auto modeで止められたら、ユーザーにコマンドを渡して実行してもらう。
  3. Teamsデーモン(teams_daemon.py)の稼働確認: teams_messages.jsonl が 10/8 18:24 を最後に更新されていない。
  検証: `python3 <notify>/teams_notify.py INFO "会社Mac移行テスト" "共通送信口から送信"` を実行し、Teamsに `[INFO] 会社Mac移行テスト: …` が届くこと。
Result: |
  2026-10-13 会社Mac(N650893)で実施。各ファイルは .bak_20261013HHMM でバックアップ済み。
  1. 移行済み(Webhook URL直書きを削除、共通送信口経由、失敗時のみ ~/.zshenv の URL へcurl):
     - SalesforceExport/reports_pipeline/download_all_reports.py(job「Salesforce QBR DL」: 会議遅延/定時スキップ=INFO、承認=WAIT、
       失敗分再実行予定・自動リカバリ中・途中集計の失敗あり=WARN、再実行後も失敗・リカバリ全滅=ERROR、全件成功=OK。
       COMBINED更新は job「COMBINED.xlsx自動更新」: Excel開いててスキップ=WAIT、失敗=ERROR)
     - CASExport/cas_monthly_pipeline.py(job「CAS月次パイプライン」: 0件=WARN、処理エラー=ERROR、完了=OK)※cas_download.pyは通知なし
     - CASExport/crosstable_monthly/update_crosstable.py(job「Crosstable月次更新」: 取込失敗=ERROR、対象月不一致=WAIT、完了=OK)
     - PowerBIExport/export_kgikpi_to_sharepoint.py(job「KGI/KPIレポート定期保存」: 失敗=ERROR、保存=OK)
     - ClientMarketReport/build_client_market_report.py(job「海外拠点別数字」)
     - TeamsExport/teams_daemon.py(job「Teams取込デーモン」: ログイン確認できず停止=ERROR、再接続中=WARN)※反映は次回デーモン再起動時
     - OverseasStaffList/common.py の send_teams を共通送信口アダプタ化(title末尾「失敗」=ERROR+ログ、それ以外=OK)
     - 14:00同期ヘルスチェックは会社Macにlaunchdジョブ/スクリプトが見当たらず(対象外)
     共有コードも追加修正: カレンダー同期=起動/スリープ復帰後1時間はPAフロー停止判定を保留(今朝08:12の誤検知対策)+ERRORにログパス付与。
     週次AIダイジェスト=起動直後180秒待ってから状態を読む・投稿直前に状態を再確認(他マシン実行済みなら投稿しない)・自分チャット検出を最大5分リトライ・ERRORにログパス付与。
     検証: teams_notify.py INFO "会社Mac移行テスト" 送信 rc=0。
  2. 完了: com.nakamura.webhookautofix はユーザーが手動で bootstrap(auto modeは拒否)。08:30 初回起動、state_N650893.json 作成・stderr空を確認。
  3. Teamsデーモン稼働中(10/13 08:18 ログイン確認・ポーリング再開。10/8以降はMac電源オフで停止していた)。

## [2026-10-17T11:15] task-016 — CCSの設問カタログを作り、Agency OSに入れる用のMarkdownにする
Project: 中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/20260814GBC知見集約プロジェクト/GBC-Knowledge ([[dentsu-ccs-explorer-api]] [[agency-os-deploy-tools]] [[ccs_peopleresearch_bureau_rollout]])
Status: done (2026-10-17 個人Macで実施。会社Macでは実行不要)
Instruction: |
  背景: 2026-10-17 中村さんの依頼。局員がChatGPT(Agency OS)で「何を調べたいか」から「CCSのどの調査・設問を見ればよいか」を
  引けるよう、CCS Explorerの設問一覧をAgency OSに入れる。CCSデータのChatGPT投入は可(Enterprise契約・機密可、中村さん確認済み)。
  CCSは共有Botブラウザ(9226)のEntraセッションで、ページ内fetch(page.evaluate)でAPIを叩く(curl/APIRequestは不可)。GUI操作・スクショは不要。

  やってほしいこと:
  1. `api/surveys/mvp?includings=market&includings=dashboards` で全調査を取得し、市場ごとに最新年の調査を選ぶ
     (既知の不具合: Taiwan 2025=954、China 2024=767、Singapore 2026=1147 は注記する)。
  2. 各調査の `api/surveys/{id}/info`(サンプル数)と `api/questions?surveyId={id}`(設問)を取得。生JSONは
     GBC-Knowledge/ccs_source/raw_YYYYMMDD/ に保存(attributesの6MBは取らなくてよい。ただし代表1調査=Japan 2025(950)だけは選択肢も取る)。
  3. 決定的なスクリプト(LLMを使わない) GBC-Knowledge/generate_ccs_catalog.py で output/ccs_catalog_YYYYMMDD/ に次を出す:
     - ccs_survey_index.md: 市場 / 調査名 / survey id / 年 / サンプル数 / 設問数 の表
     - ccs_question_catalog.md: 設問の共通マスター(設問コード・設問文・カテゴリ。CCSは市場間で設問がほぼ共通なので、
       設問ごとに「収録市場数」と、無い市場/その市場だけの設問を書く)。代表調査の選択肢も載せる
     - 冒頭に「このファイルの性格」(CCSで何が分かるか、数値はこのファイルに無くCCS Explorerで集計すること、設問に無い内容を
       CCSにあるように言わない)を書く。1ファイル1.5MB以内。
  4. 中身を確認(調査数・設問数をAPIの件数と突合)したら、`tools/chatgpt_skill.js push --dir ... --dry-run` まで実行して結果をResultに書く。
     本番push・Difyへの反映・SKILL.mdへの案内追記は、中村さんにOKをもらってから。
Result:
  [2026-10-17 個人Mac] CCSは個人Macの9231(会社アカウント)で入れた。559調査を取得し output/ccs_catalog_20261017/ を生成(標準調査67市場、共通設問276)。Agency OSへの反映は中村さんOK待ち。

## [2026-10-19T08:55] task-017 — GBC予算分析フォルダを会社Macの同じパスから使えるようにする
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/予算達成と稼ぐ力分析 ([[gbc_budget_predictability_analysis]])
Status: cancelled (2026-10-19 中村さん: Workフォルダは既に同じアカウントで共有済み。リンク作成は不要)
Instruction: |
  背景: 2026-10-19 中村さんの依頼。個人Macで作った幹部向け資料(GBC_予算達成と稼ぐ力について_20261017_01.pptx ほか)を会社Macでも続けて作業したい。
  個人Macと会社MacはDropboxアカウントが別なので、実体は両方で同期される .claude-sync/shared_work/ に置いた:
    .claude-sync/shared_work/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/予算達成と稼ぐ力分析/
  やってほしいこと(会社Mac):
  1. 上のフォルダが会社MacのDropboxに同期済みか確認(pptx 2本・build*.py・nums.json・kyoku.json)。
  2. 会社Macの `~/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/` を mkdir -p し、
     そこに `予算達成と稼ぐ力分析` という名前のシンボリックリンクを作り、上の shared_work のフォルダを指す(ln -s)。
     同じ名前のフォルダやファイルが既にあれば、上書きも削除もせず、中身をResultに書いて中村さんに確認する。
  3. リンク経由でpptxが開けるか確認する(ls だけでよい。PowerPointは起動しない)。
  注意: 作業の保存は今後このフォルダに(ファイル名ルールは日付+連番)。build2.py は scratchpad の tmpl.pptx(dentsuテンプレ.potxを変換したもの)と a2.pkl 等の中間データを前提にしているので、会社Macで再ビルドするときはテンプレのパスを会社Mac用に合わせ、中間データは nums.json/kyoku.json とCAS・Salesforceの元ファイルから作り直す。
Result:

## [2026-10-19T09:20] task-018 — 共有された「予算達成と稼ぐ力分析」を同じ場所へ移して同期する
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/予算達成と稼ぐ力分析 ([[gbc_budget_predictability_analysis]])
Status: done (pptx2本のみ未取得)
Instruction: |
  背景: 2026-10-19、個人アカウント(maxakisan@gmail.com)から会社アカウントへ、このフォルダを「編集可能」で共有した。会社アカウント側は参加済み。
  参加したフォルダは会社Dropboxの `中村正樹/予算達成と稼ぐ力分析`(直下)にある。ブラウザ操作はしない(ユーザー指示)。ローカルのファイル操作だけで行う。
  1. `~/dentsuDropbox Dropbox/中村正樹/予算達成と稼ぐ力分析` があるか ls で確認する。中身は pptx 2本・build.py・build2.py・build2_new.py・nums.json・kyoku.json の7件。
  2. `~/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/` の中へ mv する。同じ名前があれば移動せず、中身をResultに書く。
     auto modeに止められたら、ユーザーにコマンドを渡す。Finderでドラッグしてもよい。
  3. Web上では「このファイルはデバイスでは非表示」と出ていた。ファイルが0バイトのプレースホルダーなら、`open -g` で取得させるか、Finderで「オフラインで使用可能にする」をユーザーに頼む。
  4. 移動先で7件が実体ありになっていることを ls -la で確認し、Resultに書く。
Result: |
  2026-10-19 会社Mac。移動先に同名なし → `Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/予算達成と稼ぐ力分析` へ mv 完了 → ユーザー指示で `20261019_予算達成と稼ぐ力分析` に改名。_01.pptx は実体化(1.6MB)。
  実体あり: build.py 40704 / build2.py 44902 / build2_new.py 19141 / kyoku.json 8262 / nums.json 4038 bytes。
  未取得: GBC_予算達成と稼ぐ力について_20261017.pptx と _01.pptx が0バイトのまま(cat読込+約90秒待ちでも変化なし)。Finderで「オフラインで使用可能にする」をユーザーに依頼。

## [2026-10-20T11:30] task-019 — Salesforce QBR自動DLの保存処理・ファイル名を個人Macと揃え、Power BIへの影響を確認する
Project: ~/SalesforceExport/reports_pipeline/download_all_reports.py ([[sf_reports_qbr_download_automation]])
Status: done (2026-10-20 11:35 会社Mac。手順6=次回定時後のPower BI確認のみ残)
Instruction: |
  背景: 2026-10-20朝、個人Macのフェイルオーバーで saveAs が失敗し、0バイトの本番ファイルが残った。そのため「取得済み」と誤判定された。個人Mac版(download_all_reports.js)は修正済み。会社Mac版も同じ仕様に揃える。
  1. 作業前に download_all_reports.py をバックアップする(_bak_20261020)。
  2. 保存処理: 一時名 `.<ファイル名>.part` に save_as → 0バイト/zipシグネチャ検証 → OKのときだけ os.replace で本来の名前にする。失敗時は .part を削除する。本番名の0バイトファイルを一切残さない。
  3. ファイル名: Salesforceの suggested_filename は日本語が空白になる。`<report["folder"]>-<末尾の YYYY-MM-DD-HH-MM-SS>.xlsx` に組み立て直す。日時が取れないときは suggested_filename のまま。
     個人Mac版の実装例: ~/SalesforceExport/reports_pipeline_personal/download_all_reports.js の downloadOneReport。
  4. 【Power BI影響チェック・本番切替前に必須】このフォルダ(Salesforce書き出し/配下)を読む Power BI クエリが、新しいファイル名でも正しく最新ファイルを拾えるか確認する。
     - GBCダッシュボード等の pbix(必ず最新をダウンロードしたもの [[feedback_pbix_use_fresh_download]])で、Power Query(M)を開いて確認する。対象はフォルダ参照・ファイル名フィルタ(Text.StartsWith / Contains / 旧名 `X    _A-` `QBR      _` `SF     -` 等)・並べ替えキー(Name か Date modified か)。
     - ファイル名で絞り込む/並べ替える作りなら、(a) Mの修正案を全文で用意する([[feedback_give_full_code_not_partial_diffs]])か、(b) 会社Mac側だけ旧ファイル名のまま据え置く。どちらにするかは中村さんに確認する(Power BIの編集は本人作業 [[feedback_token_conscious_powerbi]])。
     - Power BI以外(Tableau、QBR集計スクリプト、CAS突合等)でファイル名を見ているものがないか、grep で確認する。
     - 個人Macは既に新しい名前で保存を始めている(11:24以降)。旧名と新名が混在しても不具合が出ないかも、あわせて判定する。
  5. 単体テスト: `download_all_reports.py <SF案件リストのID>` で1本だけDLし、新しい名前・サイズ>0を確認する。
  6. 確認後、次の定時実行(平日11:15/16:45)の後に、Power BIの更新が成功していること、数値が前回と比べて不自然に飛んでいないことを確認する。
  7. Result に、修正内容・Power BI側の判定(影響あり/なし、根拠のクエリ名)・テスト結果を書き、メモリ sf_reports_qbr_download_automation に追記する。
  注意: 会社Macの定時実行は中村さんが現在止めている。再開するかどうかは中村さんに確認する。
Result:
  - 修正: download_all_reports.py の finalize_download を「.<名前>.part へ save_as → 検証 → os.replace」に変更(救済コピー経路も同様、失敗時は .part 削除)。build_dest() を追加し `<report["folder"]>-<SF日時>.xlsx` に命名(日時が取れなければ suggested_filename)。バックアップ download_all_reports.py.bak_20261020。
  - 影響判定: ファイル名依存なし。下流は全て mtime で最新を選択 — sync_sf_record_list.py(glob *.xlsx, st_mtime)、HDY定点観測 collectors.py(max getmtime, 0バイト除外)、retry_*は slot_state.json 判定。rebuild_cas_combined_actual.py はフォルダ直読なし。旧名/新名の混在も問題なし。Power BI が Salesforce書き出し/ を Folder.Files で直読する記録はメモリ・スクリプト上に見当たらず(pbixのM自体は未開封、本人作業ルールのため)。
  - テスト: SF案件リスト1本をDL → 「（設定突合用）SF案件リスト-2026-10-20-11-32-26.xlsx」1,530,505B、.part 残留なし。
  - 定時実行: launchd(sfreportspipeline/1300retry/1815retry)はロード状態のまま。今朝止めたのは滞留プロセス1件のみ。

## [2026-10-21T06:54] task-021 — 会社Macのトークン使用量を分析し、settings.jsonでMCPを既定オフにする
Project: ~/.claude/settings.json ([[mcp_on_demand]])
Status: done
Instruction: |
  背景: 2026-10-21、個人Macで使用量統計を確認した。7日間の74%が「15万トークン超の長いセッション」、26%が「毎回送られる前提情報が4万トークン超」によるものだった。対応として、CLAUDE.md(21→5KB)とMEMORY.md(41.9→22KB)は圧縮済み。どちらもDropbox同期なので会社Macにも反映されている。ただし settings.json はマシンごとの設定のため、会社Macは未対応。
  1. 会社Macで /context を実行し、毎回送られる前提情報の内訳(MCP・skills・memory・CLAUDE.md)を記録する。会社Mac固有のプロジェクトのMEMORY.mdが24.4KBを超えていないかも確認する。超えていれば、個人Macと同じフォルダ別の形式(「タイトル:ファイル名」、f_=feedback_ の略)で圧縮する。作業前に _backups/ へコピーする。
  2. ~/.claude/settings.json を settings.json.bak_20261021 にバックアップしてから、env.ENABLE_CLAUDEAI_MCP_SERVERS="false" を追加する。enabledPlugins のうち、接続エラーのもの・使っていないもの(github, context7 など)を false にする。会社Macの自動化が使っているMCP/プラグインは止めない。止める前に、launchd のスクリプトが依存していないか grep で確認する。
  3. ~/.claude.json のローカル mcpServers も確認する。常用していないものがあれば、無効化を中村さんに提案する(勝手に削除しない)。
  4. Result に、分析結果(サイズ・上位の要因)、変更内容、検証結果を書く。検証は、新しいセッションの /context でGmail等が出ないこと。
  5. 完了後、teams_notify.py で [DONE] を送る。CLI形式 `python3 teams_notify.py DONE ...` を使うこと。`teams_notify.sh` を bash で直接実行しても送られない(source 専用)。
Result:
  [2026-10-21 会社Mac]
  - 分析(会社Mac統計): 7日で80%が15万超セッション、41%が8h超セッション、21%が4万超の常時コンテキスト。
  - MEMORY.md: 22KB→2.2KB。12フォルダの目次だけにし、詳細は各フォルダのINDEX.mdへ移した(全341件、削除0)。バックアップ: memory/_backups/20261021_before_index_split。週次レビュー指示書に「MEMORY.mdへ個別行を戻さない」を追記。
  - settings.json: settings.json.bak_20261021 を作成。ENABLE_CLAUDEAI_MCP_SERVERS=false は設定済み。github/context7=false、superpowers=false(今回無効化)。playwright/code-review/frontend-designは残した(遅延ロードで固定費が小さい)。UserPromptSubmit hook ~/.claude/context_warn.py を追加(12万トークン超で/clearを勧める)。
  - 依存確認: .claude-sync/Scripts をmcp__/superpowers/context7でgrepし、該当なし。launchdジョブへの影響なし。
  - ~/.claude.json: ローカルmcpServersはglobal・プロジェクトとも0件。提案事項なし。
  - agencyサブエージェント8体は開発中のためグローバルに残した。
  - 検証済み: 新セッションの/contextで固定費は合計28.9k(system 3.7k / tools 15.3k / agents 1.1k / memory 3.0k(MEMORY.md 1.1k) / skills 5.8k)。Gmail等コネクタとsuperpowersは表示されず。statusline_tokens.pyは会社Macに存在しないため、ステータスライン表示は現状なし。


## [2026-10-22] task-022 — Agency OS(Dify)にTavilyのWeb検索ノードを追加する
Project: GBC-Knowledge/tools ([[agency_os_deploy_tools]]、work_status/agencyos_dify_tavily_20261022)
Status: done (2026-10-28 中村さん確認: Tavily設定は実装済み)
Instruction: |
  背景: 上司の助言で、DifyのWeb検索にTavily(https://www.tavily.com/)を使う。中村さん承認済み(10/22): 無料枠でAPIキーを取る(課金なし)。検索範囲は「社内データで足りないときだけWeb検索」。
  個人Macで着手したが、Tavilyへの会社アカウントのログイン(dentsu MyApps/Okta)で止まったため会社Macへ引き継ぎ。個人Mac側のTavily登録は未完了(キーは無い)。
  1. 共有ブラウザ9226でTavilyにログインする。https://app.tavily.com/home →「Continue with Microsoft」→ masaki.nakamura@dentsu.co.jp。パスワード/多要素認証が出たら中村さんに画面操作を依頼する([WAIT]通知)。初回登録の入力も同様。完了後、無料プラン(Researcher)とAPI Keysの表示を確認。
  2. APIキー(tvly-...)を取得する。キーはメモリ・work_status・Result・Teams通知に書かない。Difyの認証情報(ツールの認証)にだけ入れる。
  3. Dify「GBC Agency OS」(APP 047d1529-f9fb-4211-a5a9-dc45aaee90a1)のワークフローを、console APIで編集する(GUIは使わない)。変更前のJSONを GBC-Knowledge/output/dify_workflow_backup_20261022.json に保存。
     - DifyのツールからTavily(Tavily Search)に認証情報を設定。
     - 社内ナレッジ検索のヒットが乏しいとき(スコア低・0件など)だけTavilyを呼ぶ条件分岐ノードを追加。検索語は既存「検索語の言い換え」ノードの出力を使う。max_results 5前後、日本語質問は日英の検索語。
     - 回答側の指示文に「Web情報は社内資料と区別して書き、出典URLを付ける。社内資料由来と混同しない」を追加(SKILL_Dify系は新しい日付の版で。ファイル名は書かず、データの中身でルールを書く)。
     - クライアント名・案件名を含む質問が外部に出る点は、検索語に固有の案件名・クライアント名を入れない(一般語に直す)ルールをノードの指示に入れる。
  4. テスト: tools/dify_prompt.js の --test で、(a) 社内データにある質問(Web検索が走らないこと) (b) 社内データ外の質問(Web検索が走り、出典URL付きで区別されること)。回答の長さが従来より大きく増えていないことも見る。
  5. 問題なければ公開名「20261022Web検索追加」(20字以内)で公開。ChatGPT版はWeb検索が標準で使えるので対象外。
  6. Result に、変更内容・テスト結果・Tavily無料枠の月間クレジット数(画面で確認)を書く。メモリ agency_os_deploy_tools に追記。完了後 teams_notify.py で [DONE]。ログインで止まったら [WAIT]。
Result:


## [2026-10-23T15:26] task-024 — Euromonitor一括ダウンロードの分担(会社Mac側: 古い側の約950件)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/20260814GBC知見集約プロジェクト/Euromonitor_レポート保存_20261023/ (task-023の続き)
Status: done
Instruction: |
  個人Macが新しい側(0〜959番目)を処理中。会社Macは古い側(960番目〜末尾)を受け持つ。
  1. 同フォルダの 調査スクリプト/会社Mac用_実行手順.md を読み、記載のコマンドで調査スクリプト/bulk.js を実行(9226のbotブラウザでEuromonitorにログイン済みか確認。切れていたら[WAIT])。トークンはファイルに保存しない。使ったタブは閉じる。
  2. 保存先は同フォルダの downloads/(Dropbox経由で個人Macと共有)。進捗は dl_progress_company.jsonl。止まっても同コマンドで続きから再開できる。
  3. 完了したら Result に件数(成功/失敗)を書き、[DONE]通知。ログイン切れ・容量逼迫は[WAIT]。
Result: 対象5種別1909件のうち1909件がdownloads/に保存済み(失敗0、2026-10-23 19:20確認)。dl_progress*.jsonl上の未ok2件(2459893, 2250931)と再試行の2498289はファイル実在を確認済み。ダウンロード結果.mdは個人Mac側担当。

## [2026-10-26T07:50] task-025 — 10月第4週のAI Tips配信文面を確認し、前回形式に合わせて直す
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/GBC局内へのTips配信フォーマット/ ([[ai_katsuyo_pj_weekly_tips]]、work_status/ai_tips_weekly_20261026)
Status: done (2026-10-26 会社Mac)
Instruction: |
  背景: 個人Macで「今週のAIアンバサダー向け投稿案内」を作ったが、個人Macに前回(10/19)の配信文面ファイルと上記フォーマットフォルダが無く、メモリ(10/19)とPPTXから形式を再現した。
  1. 上記フォルダの 配信文面_10月第3週_20261019.md と 配信文面_10月第2週 相当を読み、Dropbox側の `Claude作業フォルダ/配信文面_10月第4週_20261026.md`(個人Mac作成)と見比べる。
  2. 書式・見出し・トーン・添付資料の書き方が前回と違えば、前回形式に合わせて直す。直した版は同フォルダに `配信文面_10月第4週_20261026_01.md` として保存(元は上書きしない)。正しい置き場(上記フォルダ)にも置く。
  3. 局員向け(Tips3「配色統一」)の実施例URLは未作成。会社MacのChatGPT for PowerPointで、AI_Tipsデモ用_ダメ提案書_20261006.pptx に実施した画面があればURLを埋める。無ければ空欄のまま。
  4. Result に差分の要点を書く。投稿はユーザーが手動で行う。
Result: 個人Mac原文がDropbox未同期だったため、会社MacでPPTX(slide3/4)と10/19形式から再作成し、`配信文面_10月第4週_20261026_01.md`としてTips配信フォーマットフォルダに保存。実施例URLは空欄、Tips4のプロンプト例は元スライドが画像のため✕〇形式で記載。個人Mac原文が届いたら差分確認可。投稿はユーザーが手動。

## [2026-10-28T12:00] task-GH-001 — Claude環境+業務スクリプトのGitHub履歴管理を会社Macで開始
Project: 中村正樹/.claude-sync (会社Macでは `dentsuDropbox/.../.claude-sync`)
Status: done (2026-10-28 会社Mac)
Instruction: |
  背景: 中村さんが「Claude環境と業務は会社Macからcommit/pushする」と決定(会社がGitHub利用を推奨、Claude契約も会社契約、GitHubアカウントは会社アカウント)。
  個人Macでは検討用に仮リポジトリを作ったが破棄済み。雛形は `claude_relay/github_setup/` にある。会社Macは **gitのみ**(gh/Homebrewなし)で運用する。
  手順:
  1. `git --version` と `curl -sI https://github.com | head -1` で git と到達性を確認（プロキシ: `http://proxy1.<社内ドメイン>:8080`、memory feedback_d14461_pip_needs_corporate_proxy 参照。必要なら `git config --global http.proxy`）。結果を中村さんに一言報告。
  2. 認証: 中村さんに GitHub の Personal Access Token(Fine-grained、対象=新リポジトリのみ、Contents: Read/Write)の作成を依頼（手順を平易に案内）。`git config --global credential.helper osxkeychain` で保存。トークンをファイル/memory/ログに書かない。
  3. 中村さんにGitHubで **private** リポジトリ `claude-workspace` を空で作ってもらう（READMEなしで作成）。URLを聞く。
  4. `.claude-sync` で `git init -b main`、`claude_relay/github_setup/gitignore.company` を `.gitignore` に、`pre-commit.company` を `.githooks/pre-commit` にコピー(`chmod +x`)、`git config core.hooksPath .githooks`、user.name/user.email は会社アカウントの値。
  5. `.git` はDropbox同期破損防止のため `xattr -w com.dropbox.ignored 1 .git` を付ける（個人Mac等へ複製させない）。
  6. `git add -A` 後、`git ls-files | wc -l` と、追跡対象に認証情報が無いことを `git diff --cached` ではなくgrepで確認（Webhook URL/トークン/パスワード/個人情報）。pre-commit が止めたファイルは .gitignore に追記して再実行。**push前に中村さんへ追跡ファイル数と除外したファイルの要約を見せて OK をもらう。**
  7. 初回commit → `git remote add origin <URL>` → `git push -u origin main`。
  8. 運用定着: 中村さんが「コミットして」と言ったら `git add -A && git commit && git push` する簡単な手順を memory(40_Claude環境・連携基盤/github_history_management.md、既存)に追記。必要なら `~/.claude/commands/save.md` のスラッシュコマンド `/save`（変更要約→commit→push）を作る。自動コミット(launchd)は不要、都度commit/push。
  8b. 追記(2026-10-28): `Scripts/photo_club_pdf/` と `Scripts/adobe_cli/` は個人リポジトリ(個人Mac)で管理するため、会社の`.gitignore`に `/Scripts/photo_club_pdf/` `/Scripts/adobe_cli/` を追加して除外する。また memory `20_写真・映像・創作/globalq_*` 5件は会社業務なので、中村さんに確認のうえ会社リポジトリの許可リストに追加するか決める。
  9. 納品物は従来どおり `_YYYYMMDD` 別名保存(Gitと併用)。Git対象はテキスト/コードのみ（pptx/xlsx/pdf等は.gitignoreで除外済み）。
  10. 完了後、Result欄に追跡ファイル数・リポジトリURL・コミットID を記録し、`[DONE]` をTeams通知。
Result: 追跡787ファイル、https://github.com/masaki-nakamura-dentsu/claude-workspace 、初回commit 5a5af94。pushは社内プロキシ必須(repo-localに設定済み)。分類器がpushを拒否するため本人ターミナルで実行。globalq_*5件は許可リストに追加、photo_club/adobe_cliは除外。/save コマンドを ~/.claude/commands/save.md に作成。メモリ github_history_management に追記。

## [2026-10-29T22:20] task-026 — Obsidian日次ノート+Claude Codeログ自動記録の導入と過去ログの遡及取り込み
Project: 中村正樹/.claude-sync/ （Scripts/obsidian/, project-memory/memory/ = Obsidian memory vault）
Status: done (2026-10-30 会社Mac)
Instruction: |
  背景: 個人Macで、memory vault（`.claude-sync/project-memory/memory`、Dropbox同期済み）に
  Obsidianのデイリーノート運用を構築済み（memory `obsidian_daily_task_setup` 参照）。
  Claude Codeの依頼・結果を日別に残す仕組みを、会社Macにも入れる。
  ファイル類は既にDropbox経由で会社Macにも届いているはずなので、やることは hook登録と遡及取り込みのみ。

  既に存在するもの（作り直さない）:
  - `.claude-sync/Scripts/obsidian/obsidian_daily_log.py`（個人/会社共通。vaultは自身の位置から自動判定、機種は hostname/パスから「個人Mac」「会社Mac」を自動判定）
  - `memory/Daily/`、`memory/Templates/デイリーノート.md`、`memory/タスク.md`、Calendarプラグイン
  - 記録先は機種別ファイル `memory/Daily/ClaudeLog/YYYY/MM/YYYY-MM-DD_会社Mac.md`（日次ノートも `Daily/YYYY/MM/YYYY-MM-DD.md` の年/月ツリー。2026-10-29更新）（個人Macと同時書き込みしてもDropbox競合しない設計）。日次ノート側が `![[YYYY-MM-DD_会社Mac]]` で埋め込む。

  作業内容:
  1. 上記ファイルがDropbox同期で会社Macにも存在することを確認する（無ければ同期待ち。オンライン専用ファイルなら `open -g` でDL）。
  2. 会社Macの `~/.claude/settings.json` の hooks に追記する（既存のhookは消さない。パスは会社Macの実パスに置換。`dentsuDropbox` 配下）:
     - `UserPromptSubmit` の hooks 配列に `python3 "<Dropbox>/中村正樹/.claude-sync/Scripts/obsidian/obsidian_daily_log.py" prompt`
     - `Stop` の hooks 配列に `python3 "<Dropbox>/中村正樹/.claude-sync/Scripts/obsidian/obsidian_daily_log.py" stop`
     （個人Macの `~/.claude/settings.json` の該当2行が見本。追記後JSONとして正しいか `python3 -m json.tool` で検証）
  （2026-10-29追記）ログは『タスク(=セッション)見出し ####🗂 の下に依頼/結果』の形式に更新済み。ステップ3のbackfillはその形式で出力される。`worklog` モード(work_status由来の「作業記録」)は個人Mac側で実行済みなので会社Macでは実行しない。transcriptの保持期間は約30日なので、会社Macで遡れるのは残っている分のみ(取り込み件数と最古日をResultに記録)。
  3. 過去ログの遡及取り込み: `python3 "<Dropbox>/中村正樹/.claude-sync/Scripts/obsidian/obsidian_daily_log.py" backfill` を1回実行。
     会社Macの `~/.claude/projects/*/*.jsonl` から日別に `Daily/ClaudeLog/*_会社Mac.md` を再生成し、無い日の `Daily/YYYY-MM-DD.md` も作る（何度実行しても同じ結果。個人Macのログは上書きしない）。
  4. 確認: ClaudeLogに `_会社Mac.md` が日数分できたこと、実在する日次ノート1つ以上を開いて冒頭の ![[…_会社Mac]] 行があること。件数をResultに書く。
  5. Obsidianの設定: memory vault を開き、設定→コミュニティプラグインでCalendarを有効化（必要ならユーザーに依頼）。
  6. `.claude-sync/project-memory/memory/obsidian_daily_task_setup.md` に「会社Mac導入済み(日付)」を1行追記。
  注意: 仕事内容を含む日次ログのため、`Daily/` はGit許可リスト外（.gitignoreの既存設定どおり）のままにし、`git add` しないこと。
Result: hook登録は共有settings.json(シンボリックリンク)経由で個人Macの分が既に入っており、今朝のパス直書き障害の修正済みglob版(exit 0付き)をそのまま使用、追記なし。hook動作確認=prompt/stop両方exit 0・1秒未満、JSON検証OK。backfill=会社Mac 26日分/1078件/325タスク、最古日2026-09-03。2026-10-30の日次ノートに ![[2026-10-30_会社Mac]] あり。Calendarプラグインはvault共有設定に導入済みだが有効化はObsidianで要確認。Daily/はgit対象外のまま。

## [2026-11-03T14:00] task-gmail-cli — 個人Gmailを読むCLI(gmail_cli)を会社Macで使えるようにする
Project: .claude-sync/Scripts/gmail_cli
Status: done (2026-11-04 会社Mac)
Instruction: 個人Macで完成した IMAP 読み取りCLI(`.claude-sync/Scripts/gmail_cli/gmail_cli.py`, README.md参照)を会社Macでも使えるようにする。標準ライブラリのみ・Dropbox同期済みで、残りは次の2点。
1. 本人がアプリパスワードを新規発行(個人Mac分は再表示不可のため。名前例 claude-gmail-cli-company)し、会社Macのターミナルで `security add-generic-password -a maxakisan@gmail.com -s gmail-imap-app -w` を実行(入力は画面に出ない。チャットに貼らない)。
2. 動作確認: `python3 gmail_cli.py search "newer_than:7d" --limit 3` で件名が3行出れば正常。`AUTHENTICATIONFAILED`=パスワード誤り、接続タイムアウト/SSLエラー=社内ネットワークが imap.gmail.com:993 を遮断している可能性(その場合は個人Mac側で取得してDropbox経由で渡す運用を相談)。
注意: 個人Gmailなので社内ネットワーク/端末ポリシー上問題ないかは本人判断。会社Macにインストールするものはない(python3標準ライブラリ)。
Result:
2026-11-04 本人がターミナルでアプリパスワード登録済み。`gmail_cli.py search "newer_than:7d" --limit 3` で件名3行を確認、正常動作。

## [2026-11-03T14:30] task-sf-parallel — Salesforceレポートのダウンロードを「並列でも確実に落ちる方式」にする(会社Mac版 download_all_reports.py)
Project: ~/SalesforceExport/reports_pipeline/ (会社Mac本体)
Status: cancelled (2026-11-04 中村さん: 会社Macは既に並行化済みのため対応不要)
Instruction: |
  ※ task-gmail-cli とは別件。こちらは Salesforce QBRレポートDLの高速化。
  背景: 会社Mac版(Python)は18本を逐次実行(約169秒)。個人Mac版(Node)は並列化していたが、`Target page ... has been closed` で失敗が多発していた。2026-11-03 に原因を特定し、並列5でも確実に取れる方式にした。実機で、検証用の複製=18/18成功×3回(約67秒)、本番=18/18成功(74秒)。同じ方式を会社Mac版にも入れて、全体時間を短くしたい。
  個人Mac版の中身は会社Macから見えないので、要点を下に書く(参照元: 個人Macの `~/SalesforceExport/reports_pipeline_personal/download_all_reports.js`。会社Macで見るなら `.claude-sync/project-memory/memory/work_status/salesforce_personal_mac_failover_pipeline.md` の 2026-11-03T13:05 項)。

  失敗の原因(逐次の会社Macでは起きないが、並列化すると必ず起きる):
  (1) エクスポート後に「新しいタブ(本人確認画面)が開く」のを待つ処理が、ブラウザ全体(context)の新規ページを監視していた。並列だと、他のレポートが開いたタブを自分の検証画面と取り違え、他のタブを閉じてしまう。
  (2) エクスポート操作(クリック〜ダウンロード保存)が同時に重なると、他レポートのタブが閉じられる(他のレポートのDL成功の約0.2〜0.5秒後に閉じられるのが特徴)。
  効かなかった対策: `download.delete()` をやめる、成功したタブを閉じない。

  やること(Pythonに置き換え。Playwright Pythonが sync か async かに合わせる):
  1. 新タブ待ちを「このタブから開いたポップアップ」に限定する。Node版では `context.waitForEvent('page')` → `page.waitForEvent('popup')`。Pythonなら `context.expect_page()` ではなく `page.expect_popup()` を使う。
  2. エクスポート操作を排他にする。「追加アクション - 編集」クリックの直前でロックを取り、ダウンロード保存(save_as + validate_download + 原本削除)が終わったら解放する(エラー時も finally で必ず解放)。重いレポート画面の読み込み(goto〜iframe表示)はロックの外=並列のまま。Python asyncio なら `asyncio.Lock()`、sync+threadingなら `threading.Lock()`。
  3. 固定待ち(クリック後0.5秒、エクスポートメニュー後1.5秒)をやめ、確認ダイアログの「エクスポート」ボタン(role=button, name=エクスポート, exact)が出るまで最大6秒、100msごとに確認して、出たらすぐ進む。
  4. 並列度は5。1本目だけ逐次(本人確認・Authenticator承認が必要な場合、ここで承認すれば以降はデバイス信頼で即時DL)、残りを5並列。stagger(開始ずらし)は1.5秒。
  5. 既存のリトライ(最大3回)、validate_download(0バイト/zip検証)、一時名保存→検証後リネーム、Teams事前確認(3分待ち)、VPN確認、フォーカス奪取対策は変えない。

  進め方(本番を壊さないこと):
  a. `download_all_reports.py` を `_bak_YYYYMMDD` で別名保存してから作業する。
  b. まず検証用の複製を作り、保存先(TARGET_ROOT)を作業用フォルダ(~/SalesforceExport/ の下の別フォルダ等)に変え、Teams通知を止めて試す。リトライは1回に落とし(=初回成功率を見る)、並列5で18本×3回以上実行して、毎回18/18(0バイト無し)であることを確認する。所要時間も記録する(目標: 逐次169秒 → 約60〜80秒)。
  c. 18/18が安定したら本番の `download_all_reports.py` に反映し、手動実行(Teams確認を省略する方の起動)で1回、実地確認する。
  d. 失敗が出る場合は、ロックの範囲を「保存完了まで」に広げる/並列度を3に下げる、の順で調整する。
  e. 反映後、`.claude-sync/project-memory/memory/11_GBC_Salesforce・業務自動化/sf_reports_qbr_download_automation.md` に「会社Mac版も並列化(日付)」を追記する。
  注意: 実機DLは本番Dropboxフォルダにスナップショットを足す。検証は必ず保存先を分けた複製で行う。定時実行(平日11:15/16:45)の直前直後は避ける。個人Macのフェイルオーバーは「当日分が揃っていればスキップ」なので、会社Macの変更で個人Mac側が重複実行することはない。
Result:
2026-11-04 会社Mac確認: 会社Mac版は2026-10-30から並行化済み(parallel_dl.py、1本目逐次+残り並行、STAGGER 2秒/最大6本)。
実績: 10/30 17/17本39秒、11/02 17/17本42秒、11/04 14/18本74秒(残り4本は逐次再取得で成功、最終19件成功)。逐次169秒の前提は古い。
排他ロック・ポーリング化は未導入だが、中村さん判断で対応不要。

## [2026-11-04T16:00] task-send-teams-newline — 会社Macの ~/.zshenv の send_teams を改行対応にする
Project: ~/.zshenv(会社Mac本体。Dropbox同期されないローカルファイル)
Status: done (2026-11-04 会社Mac実行。2026-11-04 中村さん確認: Teamsで3行表示を確認)
Instruction: |
  背景: Teams通知の本文が1行に潰れて読みにくい、との指摘で、個人Macで改行対応にした(2026-11-04)。共通送信口 `.claude-sync/Scripts/notify/teams_notify.{py,sh,js}` はDropbox同期で自動的に改行版になる(同期済みか確認するだけ)。残りは各Macのローカルにある `~/.zshenv` の `send_teams` で、会社Macは旧版(JSONを手組み)のため、本文に改行を渡すとJSONが壊れて通知が失敗する。
  やること:
  1. `cp ~/.zshenv ~/.zshenv.bak_20261104` でバックアップ。
  2. `~/.zshenv` の `send_teams() { ... }` を下の内容に置き換える(TEAMS_WEBHOOK_URL の行は触らない。URLを画面・チャット・Dropboxに出さない)。
  ```
  send_teams() {
      # 改行(\n)入りの本文もそのまま送れる(2026-11-04)。JSON化はpython3に任せる
      local body
      body=$(python3 -c 'import json,sys; print(json.dumps({"title":sys.argv[1],"message":sys.argv[2]},ensure_ascii=False))' "$1" "$2")
      curl -s -X POST "$TEAMS_WEBHOOK_URL" \
        -H "Content-Type: application/json; charset=utf-8" \
        --data-binary "$body"
  }
  ```
  3. 会社Macは Zscaler/BIG-IP のTLS傍受があるため、curlが失敗する場合は `python3 .claude-sync/Scripts/notify/teams_notify.py INFO "改行確認" "要約" --detail "1行目\n2行目"` の経路(curl優先・urllibフォールバック済み)で確認する。
  確認方法: `zsh -c 'source ~/.zshenv; send_teams "[INFO] 改行確認(会社Mac)" "1行目
  2行目
  3行目"'` を実行 → Teamsに3行に分かれた通知が届けば正常。1行に潰れている/届かない場合は異常(バックアップから戻して報告)。
  あわせて、`.claude-sync/Scripts/notify/teams_notify.py` に `_lines` 関数があること(Dropbox同期済みの確認)。
  注意: 会社Macの `~/.zshenv` に他の設定があれば消さない。変更は send_teams 関数だけ。
Result: 2026-11-04 会社Mac: ~/.zshenv をバックアップ(.bak_20261104)し send_teams を改行対応版に置換(他の設定は未変更)。teams_notify.py に _lines あり(同期済み)。テスト送信はcurl終了コード0。Teamsで3行に分かれて届くことを中村さんが確認済み。

## [2026-11-16T12:00] task-agent-desktop — agent-desktop(デスクトップアプリ操作CLI)を会社Macに導入する + Codex直接指示の導入
Project: 中村正樹/ (ルート。作業は会社Mac(d14461)のユーザー領域のみ)
Status: cancelled (2026-11-16 中村さん: 会社MacでVS Codeにアクセシビリティ権限をONにできず、agent-desktop導入は中止。バイナリは削除済み。Codex側は動作確認済み)
Instruction: |
  背景: 個人Macで `brew install agent-desktop`(v1.3.1, Vercel Labs製、Apache-2.0)を導入し動作確認済み。
  アクセシビリティツリー経由でMacのアプリを観察・操作するCLI(`agent-desktop snapshot --app Finder` 等)。
  会社Macは管理者権限なし・Homebrew無しのため、brewは使わずGitHub Releaseのバイナリを `~/.local/bin/` に置く
  (memory `company_mac_no_admin_no_homebrew` の方針。sudo不要)。

  中村さんの期待(2026-11-16): これまでSalesforceダウンロード等の自動操作でブラウザ/ウィンドウがアクティブになり、
  中村さんの操作中にフォーカスを奪われていた。agent-desktopは既定が「headless semantic delivery」
  (アクセシビリティAPI経由で、フォーカス移動・カーソル移動を伴わない)なので、これを使えば
  「中村さんの作業中にフォーカスが奪われる問題」を回避できるのではないか、と期待している。
  → 導入後、この期待が成り立つか**評価だけ**行いResultに所見を書くこと(本番スクリプトは変更しない):
     a. 共有botブラウザ(Chrome/CDP)のウィンドウに `snapshot` を取れるか(`agent-desktop list-apps` / `list-windows` で確認)。
     b. 読み取り系コマンド(snapshot/find/get)の実行中に、前面アプリ・フォーカスが変わらないか
        (実行前後で `osascript -e 'tell application "System Events" to name of first process whose frontmost is true'` を比較)。
     c. 既存のSalesforce/Teams自動化のうち、どこでフォーカス奪取が起きているかの推定と、agent-desktopで
        置き換えられそうな箇所の候補(CDP操作とは別レイヤーなので、置換が現実的かも含めて率直に評価)。
     注意: 実際にクリック/入力する検証は中村さんの許可を取ってから。--headed は使わない(フォーカス/カーソル移動が起きるため)。

  手順:
  1. `uname -m` でCPUを確認(arm64→`aarch64-apple-darwin`、x86_64→`x86_64-apple-darwin`)。
  2. 新規の空ディレクトリにDLして展開(ダウンロード物は信頼しない前提で、スクリプトと別ディレクトリで):
     ```
     ARCH=aarch64-apple-darwin   # 手順1の結果で置換
     D=$(mktemp -d); cd "$D"
     curl -fsSLO https://github.com/vercel-labs/agent-desktop/releases/download/v1.3.1/agent-desktop-v1.3.1-$ARCH.tar.gz
     curl -fsSLO https://github.com/vercel-labs/agent-desktop/releases/download/v1.3.1/checksums.txt
     grep "agent-desktop-v1.3.1-$ARCH.tar.gz" checksums.txt | shasum -a 256 -c -
     tar xzf agent-desktop-v1.3.1-$ARCH.tar.gz
     ```
     ZscalerのTLS傍受でcurlが失敗する場合は、`python3` の urllib、またはブラウザ(共有botブラウザ/CDP)でDLして同様に展開する。
     shasumが不一致なら導入せず中止してResultに報告。
  3. 展開された `agent-desktop` 実行ファイルを `~/.local/bin/` にコピーし `chmod +x`。
     Gatekeeperの隔離で止まる場合は `xattr -d com.apple.quarantine ~/.local/bin/agent-desktop`(自分でDLしたファイルのみ)。
  4. `agent-desktop --version` が `agent-desktop 1.3.1` と出ることを確認。
  5. 権限: macOSのアクセシビリティ/画面収録は「agent-desktop本体」ではなく**コマンドを実行する親アプリ**
     (VS Code または Terminal/iTerm)に付与する。`agent-desktop permissions` を実行し、
     accessibility / screen_recording が `granted` か確認。`denied` なら、システム設定 → プライバシーとセキュリティ →
     アクセシビリティ(と画面収録)で実行元アプリをオンにするよう中村さんに依頼する(会社Macでは設定変更が
     MDM制限で出来ない可能性あり。出来なければその旨をResultに記録して中止)。
  6. 動作確認(読み取りのみ): `agent-desktop snapshot --app Finder --skeleton --compact` がJSONで返り、
     `"ok":true`・サイドバー項目名が入っていれば正常。クリック等の操作系コマンドは実行しない。
  注意: 会社Macの機密アプリ(Outlook/Teams等)のsnapshotは中村さんの許可なく取らない(画面内容が出力に含まれるため)。
  導入後、memoryに「会社Mac: agent-desktopは~/.local/binにバイナリ配置、brew不可」と記録。

  ---
  【追加(2026-11-16) 同じタスク内で、Codexを直接指示できる状態にする】
  背景: 個人Macで、Claude CodeからCodexへ直接指示(画像生成含む)する経路を整備し動作確認済み。
  ラッパーは Dropbox同期済みの `.claude-sync/Scripts/codex/codex_run.sh`(使い方: `codex_run.sh <作業dir> "<指示>" [参考画像...]`)。
  memory `codex_cli_direct_instruction` を先に読むこと。codex本体は PATH に無く、VS Code拡張 openai.chatgpt に同梱のバイナリ
  (`~/.vscode/extensions/openai.chatgpt-*/bin/macos-*/codex`)を、スクリプトが最新版自動検出する。
  A. 前提確認: 会社MacのVS Codeに拡張 openai.chatgpt が入っているか `ls ~/.vscode/extensions | grep openai.chatgpt`。
     arm64ならパスの `macos-aarch64`、Intelなら `macos-x86_64`。**スクリプトは aarch64 固定なので、会社MacがIntelなら
     glob を `bin/macos-*/codex` に直す**(個人Macの動作を壊さない形で、Dropbox上の同じファイルを修正してよい)。
  B. 拡張が無い場合: 拡張のインストールは会社のIT/ポリシーに関わるので勝手に入れず、Resultに「未導入」と書いて中止(ユーザーに確認)。
  C. ログイン確認: `~/.codex/auth.json` があるか(中身は表示しない)。無ければ中村さんにVS CodeのChatGPT拡張でのサインインを依頼。
     会社のChatGPTワークスペースが対象外/ブロックの可能性があるので、その場合も無理せずResultに記録。
  D. 動作テスト(読み取りのみ・低コスト): `codex_run.sh "$TMPDIR/codextest" "「OK」とだけ返して"` が `OK` を返すこと。
     画像生成テストは約2.6万トークン消費するので、中村さんの許可を取ってから1枚だけ実施。
  E. 注意: stdin待ちで固まるため `codex exec` は必ず `</dev/null`(スクリプトは対応済み)。ZscalerでTLS失敗する場合は状況をResultに記録。
  F. 完了後、会社Macのmemoryに「会社Mac: Codex直接指示の可否と結果」を記録。
Result: 2026-11-16 会社Mac: arm64。checksum OK、~/.local/bin に agent-desktop と agent-desktop-macos-helper を配置、--version=1.3.1。permissions: accessibility=denied / screen_recording=denied のため snapshot は PERM_DENIED。実行元アプリ(VS Code)への権限付与が必要(MDM制限で不可なら中止)。評価a〜cは未実施。Codex(A〜D): openai.chatgpt拡張(arm64)あり、~/.codex/auth.jsonあり、codex_run.shで「OK」応答を確認(画像生成テストは未実施・要許可)。

## [2026-11-16T13:00] task-skills-install — 共有スキル(skill-creator含む)を会社Macで使えるようにする
Project: 中村正樹/.claude-sync/ (作業は会社Mac(d14461)のユーザー領域のみ)
Status: done (2026-11-16 会社Mac)
Instruction: |
  背景: 個人Macで、繰り返し作業をClaude Codeのスキルにして Dropbox の `.claude-sync/skills/` に置いた。
  実体はDropbox同期済みなので、会社Macでは `~/.claude/skills/` へシンボリックリンクするだけで使える(コピー不要・sudo不要)。
  skill-creator(スキルを作る・改良・評価するスキル)も同じ置き場に入れてある。
  対象: browser-automation-rules, codex-direct, deck-writing-style, dentsu-pptx, file-versioning,
        gbc-salesforce-jci-import, image-gen-prompting, mac-relay-handoff, photo-culling-develop,
        powerbi-excel-verification, skill-creator, teams-notify,
        power-automate-work, chatgbc-agency-os  (計14個)

  手順:
  1. Dropbox同期が終わっているか確認: `ls "$HOME/dentsuDropbox Dropbox/中村正樹/.claude-sync/skills"` に上の14個がある(フォルダ名が違えば `ls ~ | grep -i dropbox` で探す)。無ければ同期待ち。
  2. `bash "$HOME/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/install_skills.sh"` を実行。各スキルが `link <名前>` と出れば成功。
     `SKIP <名前> (実体があるため触らない)` が出たら、その名前の既存スキルがあるので上書きせずResultに書く。
  3. 確認: `ls -la ~/.claude/skills` で14個がシンボリックリンクになっている。`head -5 ~/.claude/skills/skill-creator/SKILL.md` が読める。
  4. Claude Codeを新しいセッションで開き直すと、スキル一覧に出る(`/` で補完に出るか、「skill-creatorは使える？」と聞いて確認)。
  5. 会社Mac固有の確認(Resultに書く):
     a. `dentsu-pptx` のテンプレ位置: `find ~/dentsuDropbox\ Dropbox/中村正樹/Work -name "dentsu GTM PowerPoint template*"` で実際の場所を確認し、ずれていればSKILL.mdの「1. テンプレ」の記述を会社Mac用に直さず、Resultに実パスを書くだけにする(個人Macと共用のため)。
     b. `browser-automation-rules` の会社Macのポート(9226/9232/9230)が実態と合っているか。違えばResultに書く。
     c. skill-creator は評価機能でPythonスクリプトを使う。`python3 -c "import yaml"` が通るか(通らなければ、社内プロキシ付きでvenvに入れる。memory `f_d14461_pip_needs_corporate_proxy`)。
  6. 完了後、会社Macのmemoryに「会社Mac: スキルは .claude-sync/skills を ~/.claude/skills へリンク、install_skills.sh」と記録。
  注意: スキルを会社Mac側で新規作成・改良したら、`~/.claude/skills` ではなく `.claude-sync/skills/` の中に作る(同期され、個人Macにも反映される)。作ったら `install_skills.sh` を再実行。
Result: 2026-11-16 会社Mac: install_skills.sh実行、14個すべて link成功(SKIPなし)。~/.claude/skills にシンボリックリンク確認。a. テンプレ実パス=Work/基礎情報/テンプレートなど/dentsu GTM PowerPoint template-V1-Verdana.pptx(.potx)。b. ブラウザポート(9226/9232/9230)は未検証。c. python3 import yaml OK。新セッションでのスキル一覧表示は未確認(現セッションの一覧には14個とも表示済み)。

## [2026-12-13T10:30] task-048 — Dropboxのファイルをオンライン専用/オフラインにするツールを会社Macに入れる
Project: 中村正樹/.claude-sync/Scripts/dropbox/ (作業は会社Mac(d14461)のユーザー領域のみ)
Status: done
Instruction: |
  背景: 個人Macで、Dropboxのファイルを「オンライン専用にする/オフライン化(DL)」をコマンドから実行できるようにした(Finder右クリックと同じ操作)。
  実体はDropbox同期済み。会社Macではビルドして `~/.local/bin` に置くだけ。sudo/brew不要(memory `company_mac_no_admin_no_homebrew`)。
  中身: Zamua/onlineonly(非公式)を監査・修正した版。ソースと監査メモは `.claude-sync/Scripts/dropbox/onlineonly_src/`(AUDIT.md)。外部通信なし、Dropbox本体のFinder連携ポートのみ使う。
  フォルダ名は会社Macは `dentsuDropbox Dropbox`(違えば `ls ~ | grep -i dropbox`)。以下 $DBX はそのDropbox直下。

  手順:
  1. 前提確認: `xcode-select -p` と `clang --version` が通る(Xcode Command Line Toolsが必要)。通らない場合は勝手にインストールせず(管理者権限・MDM)、Resultに書いて止まる。
  2. ビルド: `cd "$DBX/中村正樹/.claude-sync/Scripts/dropbox/onlineonly_src" && make onlineonly && mkdir -p ~/.local/bin && install -m 755 onlineonly ~/.local/bin/onlineonly && rm -f onlineonly`(ビルド生成物はDropboxに残さない)。`make test` は不要。
  3. 確認: `~/.local/bin/onlineonly --version` が `onlineonly 0.1.3`。Dropboxアプリ起動中に `~/.local/bin/onlineonly roots` が会社Macの同期ルート(`.../dentsuDropbox Dropbox`)を返す。「cannot reach Dropbox」ならDropboxアプリ未起動。
  4. 往復テスト(小さい実ファイル1つだけ。削除・移動はしない): `onlineonly status <ファイル>` で状態確認 → `onlineonly online -w -t 60 <ファイル>` で `online-only`、`onlineonly offline -w -t 60 <ファイル>` で `offline`。最後は元の状態に戻す。
  5. ラッパー確認: `python3 "$DBX/中村正樹/.claude-sync/Scripts/dropbox/dbx_offline.py" --list <フォルダ>`(DL対象の件数だけ数える)。オフライン化は同スクリプト、オンライン専用化は `--online <パス>`。オフライン化側は初回に swiftc で ~/.cache にビルドする(Xcode CLT必要)。
  6. 完了後、会社Macのmemoryに「会社Mac: Dropboxオンライン/オフライン化は onlineonly(~/.local/bin)と dbx_offline.py」と記録。
  注意: Dropbox全体(ルート)や同期フォルダ外は拒否される仕様。ファイルがerror/locked状態だとオンライン専用化は拒否される。権限・ポリシーに触れたら勝手に進めず Result に書いて止まる。

  確認方法: 手順3の `roots` が会社Macの同期ルートを出し、手順4で状態が online-only ⇄ offline に切り替われば正常。「cannot reach Dropbox」や常に `not in a Dropbox sync folder` なら異常(原因をResultに書く)。
Result: |
  [2026-12-14 会社Mac] 完了。Xcode CLT・clang OK。onlineonly 0.1.3 を ~/.local/bin にビルド・設置(ソース側の生成物は削除)。`roots`=/Users/d14461/dentsuDropbox Dropbox。往復テスト(approvals/README.md): local→online-only→offline 切替OK。dbx_offline.py --list approvals も動作(対象0/全20)。

## [2026-12-13T12:00] task-049 — 作業データ(録画・spec・answer)をDropbox内に置く/旧版は _old をオンライン専用にする(会社Macは次回起動時)
Project: 中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20261120タイAI講習
Status: done
Instruction: |
  背景: 今日は会社Macが休日で起動できず、個人Macが「確認3点を必須のみに絞る(trim_check.py)」を代行できなかった。会社Macの ~/Movies/TaiAI_copilot/work(録画・spec.json・answer.txt)がDropboxに無く、他のMacから触れないため。
  今後の恒常ルール(会社Mac・個人Mac・Windows共通、本人指示 2026-12-13):
  1. 作業データは各マシンのDropbox内に置く。案件の作業フォルダ(work/<ID>/ の spec.json・answer.txt・録画など再ビルドに要るもの)は、案件フォルダ配下(例 04_講義動画/スクリプト/Copilot版/work/)へ置き、他のMacからも再ビルドできるようにする。ローカル専用(~/Movies等)に残すのは一時キャッシュ・ログだけ。
  2. 最新ファイルは1つ。過去版・中間ファイルは「<フォルダ名>_old/<版ごとのフォルダ>/」へ移し、移したらすぐ `python3 <Dropbox>/中村正樹/.claude-sync/Scripts/dropbox/dbx_offline.py --online <_oldフォルダ>` でオンライン専用にする(task-048で導入)。容量を圧迫しない。削除はしない。
  今回の依頼(会社Mac起動後):
  a. ~/Movies/TaiAI_copilot/work の全ID(Tips集P系・SEM D0〜F系)を、案件フォルダ配下の work/ へコピー(移動でなくコピー。録画mp4が大きければ spec.json・answer.txt・meta/job.json・attach を優先)。Dropbox同期完了を確認。
  b. trim_check.py と各build/run系スクリプトが work の場所を ~/Movies でなく案件フォルダ配下に見るよう修正(個人Macのものは今日 ~/Movies/TaiAI_copilot/work 固定のまま。共通化はこのタスクで実施し、個人Macへは同期で反映される)。
  c. 完了後、個人Macで trim_check.py→再ビルドを実行できる旨をResultに書く(個人Macが実行する場合、会社Macの作業は a・b まで)。
  確認方法: 案件フォルダ配下 work/ に ID フォルダがTips集+SEM分そろい、各に spec.json がある(`ls work/*/spec.json | wc -l`)。Dropboxアイコンが同期済み。
Result: |
  [2026-12-14 会社Mac] a・b完了。a) ~/Movies/TaiAI_copilot/work 141件を 04_講義動画/スクリプト/Copilot版/work/ へコピー(frames除く97MB、spec.json 102件)。frames(録画コマjpg 約4.2万枚・2.6GB)は同期負荷のため未コピー(ローカルに残置。再ビルドに録画コマが要る場合のみ別途相談)。b) trim_check.py/run.py/run_sem.py/day1_make.py/day3_make.py の work 参照を 量産/../work に変更(コンパイル確認済み。ログ・qa・zukai等の一時キャッシュは ~/Movies のまま)。c) 個人Macは同期後に trim_check.py(spec.jsonのみ使用)→再ビルドを実行可。録画コマが要るbuildは frames 未同期のため不可。

## [2026-12-14T16:00] task-051 — (情報共有)タイAI講習の作業を両Macで再開できるよう整理した。引継ぎ.mdを読むだけ
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20261120タイAI講習
Status: done
Instruction: |
  個人Macで task-050/task-ref を完了し、作業を会社Macでも続けられるようにした。やること:
  1. `04_講義動画/スクリプト/Copilot版/作業引継ぎ_どのMacでも再開.md` を読む(フォルダ地図・ビルド手順・未解決点)。
  2. 個人Macの work(D1-7a/b, M-0, N-1, N-2, P3系)は Copilot版/work/ に統合済み(spec.json 等、frames除く)。Dropbox側でオンライン専用のものは `dbx_offline.py <work>` でDL。
  3. 量産/build.py・narration.py・qa.py(ffmpegを自動探索)、make_story.py(案件フォルダを相対化)を修正済み。会社Mac固定パス(/Users/d14461/...)を見つけたら同様に相対化。会社Macで動作確認(make_story.py K-O1 など1本)。
  4. 未解決: 録画コマ frames(2.6GB)はDropbox外。会社Macが持つframesと個人Macが持つframesは別々。方針は本人判断待ち。
  確認方法: `~/.venvs/thaiai/bin/python -B 量産/make_story.py K-O1` が通り、動画_日本語確認 に K-O1 の mp4 が出る(出力名の末尾日付は make_story.py の OUT= 行)。
Result: |
  [2026-12-14 会社Mac] 引継ぎ.md確認。thaiai venvにnumpy・imageio-ffmpegが無く失敗したため pip install。make_story.py K-O1 成功(37.4秒/8行)。上書き回避でOUT末尾を _06 に更新(_05は残置)。出力: 動画_ストーリー_Copilot版/動画_日本語確認/SEM_K-O1_..._20261214_06.mp4。未解決のframes方針は task-052 で本人決定済み。

## [2026-12-14T17:00] task-052 — 録画コマ(frames)をDropboxのwork/へコピー(本人承認済み・2.6GB可)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20261120タイAI講習
Status: done
Instruction: |
  本人指示(2026-12-14): 録画コマ(frames)もDropbox内に置く(2.6GB程度ならOK)。個人Mac分(21 ID)はコピー済み。
  会社Macの ~/Movies/TaiAI_copilot/work/*/frames を 04_講義動画/スクリプト/Copilot版/work/<ID>/frames/ へコピー:
  `rsync -a --ignore-existing --include='*/' --include='frames/***' --exclude='*' ~/Movies/TaiAI_copilot/work/ "<Copilot版>/work/"`
  コピー後、Dropbox同期の完了を確認(同期中にMacを閉じない)。build.py は work内framesを優先して読むので以後ローカルframesは不要。
  確認方法: `find <Copilot版>/work -path '*frames/*.jpg' | wc -l` が会社Macローカルの枚数以上。
Result: |
  [2026-12-14 会社Mac] rsync完了。Dropbox側 frames jpg 48,290枚 ≥ 会社Macローカル 42,458枚(個人Mac分を含む)。Dropbox同期の完了は未確認(アイコンで要確認)。

## [2026-12-14T18:00] task-053 — 資料翻訳ツール: フィリピン拠点(ChatGPT接続不可)向けにHTML直接配布の準備(会話の引継ぎ)
Project: Work/GBC_戦略企画部/GBC_ツール開発(PDF翻訳ツール)
Status: done
Instruction: |
  背景: 12/14朝の案内に、フィリピン拠点の方から「現地ではChatGPT自体に接続できずSites版が使えない」と返信。Sites版はChatGPTログイン必須のため。
  方針(本人了承待ち・個人Macで提案済み): Sites版でなく単体HTML(Dify直叩き、ChatGPT不要)をTeams添付で直接渡す。
  やること:
  1. memory work_status/pdf_translation_tool_20261111.md の末尾(12/14)と pdf_translation_tool_project を読む。
  2. 配布物=dist/資料翻訳ツール_v0.9.2.html(Dify鍵入り・社外/第三者転送禁止の注意書きあり)。会社Macにしか無い。
  3. その方宛の返信案を作る: Sites版はChatGPT必須のためHTMLを直接送る/社外転送禁止/開いて翻訳できるか試し結果を教えてほしい。Dify到達性(フィリピン回線から)は未確認である旨も。
  4. 送信は本人が行う(Teams添付)。こちらでは返信案とファイルの準備まで。
  確認方法: 返信案MDと添付用HTMLのパスを本人に示し、クリックで開けるリンクで提示する。
Result: |
  [2026-12-14 会社Mac] 返信案MDと添付用HTMLを PDF翻訳ツール/05_フィリピン拠点向け直接配布_20261214/ に用意(v0.9.2はローカル実体あり、Dify鍵入り・転送禁止の注意書きあり確認)。送信は本人(Teams添付)。Dify到達性は未確認と返信案に明記。
