---
name: browser-account-routing
description: 作業用ブラウザはログインするアカウントの種類(dentsu.co.jp会社/個人Gmail/ChatGPT Enterprise/aicon共有)で使い分ける。マシン別のポート・プロファイル・作業の対応表
metadata:
  node_type: memory
  type: feedback
  originSessionId: a464ea17-1665-41fd-bcae-d201d0b777a4
  modified: 2026-10-12T00:43:37.134Z
---

**ルール(2026-10-12 ユーザー指示)**: ブラウザ自動操作では、どの作業用ブラウザを使うかを**その作業で使うアカウントの種類**で決める。新しい作業を作るときも、既存の作業を直すときも、まず「この作業はどのアカウントの作業か」を決め、下の表のそのアカウント用ブラウザにつなぐ。違うアカウントのブラウザに相乗りしない。

**Why:** 個人Macの共有ブラウザ(9227)は個人Gmail系のログインなのに、Salesforceバックアップがそこで動いていて全件失敗した(2026-10-12、[[sf_reports_qbr_download_automation]])。会社用(dentsu-work-bot/9231)に分けたら解決した。1つのプロファイルに複数のアカウントを混ぜると、Googleのアカウント選択で止まる・SSOが切れる・違うアカウントで操作するといった事故が起きる([[chatgpt_web_automation]] 2026-09-17の例)。

**How to apply:**
- 新しいWebサービスを自動化するときは、そのサービスに入るアカウントを確認し、表のブラウザを使う。そのアカウント用のブラウザが無いときだけ、新しいプロファイルを空いているポートで作って、この表に追記する。
- 作業を新しいブラウザへ移したら、表の「作業」欄を更新する。
- [[shared_bot_browser]]の「1台に共有ブラウザ1つ」ルールは、**同じアカウントの中で**共有する、という意味に読み替える。
- ログインが切れていたら、ウィンドウを画面に出してユーザーにログインしてもらい、終わったらすぐ画面外(-2500,-2500)へ戻す。

## 個人Mac(ICPTokyo2022, maxakisan) — 2026-10-12時点

| ポート | プロファイル(`~/.chrome-profiles/`) | アカウント | 作業 |
|---|---|---|---|
| 9231 | dentsu-work-bot | **会社** masaki.nakamura@dentsu.co.jp (dentsu MyApps SSO / Microsoft Entra / dentsu Japan Okta) | Salesforce QBRバックアップ(代行)とSalesforce関連全般、Teams CLI・自分宛て投稿・SF事前確認、Outlook CLI、GBC週報DL、AI Teamsダイジェスト(バックアップ側launchd)、Dify |
| 9229 | chatgpt-work-bot | **会社** ChatGPT Enterprise (dentsu.co.jp) | 仕事用ChatGPTの自動操作([[chatgpt_web_automation]]、`~/Scripts/chatgpt_project_test/`) |
| 9227 | timetree-bot (「共有ブラウザ」) | **個人** Gmail系 | TimeTree、МФК PHOTOSのSNS投稿([[mfk_photos_posting_access_gap]])、freee会計(合同会社AWIT、[[freee_accounting_internal_api_registration]]) |
| 9230 | maxakisan-bot | **個人** maxakisan@gmail.com | 個人用ChatGPT、個人アカウントで入るWebサービス |
| 9228 | powerautomate-bot / aicon-bot | **部門共有** aicon@dentsu.co.jp | 出退勤報告のPower Automate([[powerautomate_attendance_summary_project]])、アレココSharePointの管理([[gbc_kpikgi_sharepoint_export]])。aiconの操作はユーザー手動が原則([[feedback_powerautomate_aicon_browser_manual_only]]) |
| 9223 | nobrock-maps-bot | 個人Google | **廃止(2026-12-15)**。Googleマップのリスト保存も9227(maxakisan@gmail.com)の新規タブでやる。9223を新規に立ち上げない |

**2026-10-12 移行完了**: それまで9227で動いていた会社アカウントの作業をすべて9231へ移した(ユーザーがTeams/Outlook/Difyに9231で1回ずつログイン)。
- `~/Scripts/teams_cli/lib.js` → 9231(Teamsの新URL teams.cloud.microsoft も認識するよう修正)。`teams list`で動作確認済み(ユーザー自身のターミナル実行でも確認)。
- `.claude-sync/Scripts/outlook_cli/lib.js` → 個人Macは9231(会社Macは9226のまま)。`list.js --limit 3`で確認済み。
- `.claude-sync/Scripts/GBCWeeklyReport/*.js` → 既定ポート9231(会社Macは`GBC_BOT_PORT=9226`)。SalesforceログインはSFバックアップで確認済み、本番DLは次回の週報時に初確認。
- `com.nakamura.aiteamsdigest.backup.plist` → `AI_DIGEST_BOT_PORT=9231`/`dentsu-work-bot`。RunAtLoadで即投稿されないよう、RunAtLoadを一時的に外して読み込み直してから元のファイルに戻した(launchd上は9231で読み込み済み)。初の実行は次回火曜8:00(主ジョブが動かなかった週のみ)。
- `download_all_reports.js` の Teams事前確認 → `TEAMS_PORT=9231`。
- Dify → 9231でログイン済み(スクリプトなし、手動・アドホックな操作のみ)。
- 変更前ファイルはそれぞれ `*_bak_20261012.*`(plistは `~/SalesforceExport/aiteamsdigest.backup.plist_bak_20261012`)。
- 9227(timetree-bot)には今、個人Gmail系の作業だけが残っている。

## 会社Mac(d14461) — 2026-11-27に固定(ユーザー指示「必ず開くブラウザは固定して」)

**この4組以外で立ち上げない。ポートとプロファイルを入れ替えない。**

| ポート | プロファイル | アカウント | 作業 |
|---|---|---|---|
| 9226 | `~/SalesforceExport/browser_profile` (共有) | **会社** masaki.nakamura@dentsu.co.jp | Salesforce、Teams daemon、CAS、Outlook CLI、Power BI、ChatGPT、Gemini(仕事) |
| 9232 | `~/.chrome-profiles/globalq-bot` | **Global Q共有** globalq@dentsu.co.jp | Viva Engage投稿、globalonedentsu のList4/List5 |
| 9229 | `~/.chrome-profiles/powerautomate-aicon-bot` | **部門共有** aicon@dentsu.co.jp | aiconの操作(手動原則) |
| 9230 | `~/.chrome-profiles/maxakisan-bot` | **個人** maxakisan@gmail.com | Gmail、TimeTree、muse、採譜サービス |

- `~/.chrome-profiles/aicon-bot`(旧、9228)は**使わない**。過去の作業メモの9228表記は古い。保存パスワードが別になるため(削除はしていない)。
- 2026-11-27朝は powerautomate-aicon-bot が9228で起動していた。次のMac起動から9229。

**注意(2026-10-12)**: TeamsのURLは `teams.microsoft.com` → `teams.cloud.microsoft` に移行している。Teamsタブを探すコードは両方を認識すること(teams_cli・SFパイプライン・weekly_ai_digest.pyは対応済み)。


**2026-10-18 ユーザー指示(厳守)**: 同じアカウントの作業は同じブラウザで行う。TimeTreeもエアコン業者とのやり取り(ミツモア・くらしのマーケット・Gmail)も、すべて個人アカウント **maxakisan@gmail.com** の作業なので、個人Macでは **9227(timetree-bot、常駐の共有ブラウザ)** に新しいタブを開いて作業し、終わったらそのタブだけ閉じる。**別のブラウザ(9230 maxakisan-bot)を新しく立ち上げない**。アカウントが違う場合だけ別ブラウザでよい。
- 10/14〜10/18に9230を立ち上げてミツモア・くらしのマーケットにログインしたのは誤り(9230は10/18に閉じた)。この2サイトは9227にはまだログインしていないので、次回はユーザーに9227でログインしてもらう。
- 9230に残っている個人ChatGPTのログインも、次に必要になったときに9227へ移す(新規に9230は起動しない)。

関連: [[feedback_company_account_services_any_machine]](dentsu社内サービスは個人Macの9231でも入れる)

**2026-11-03 再発(厳守)**: 調査中にdentsu.co.jpのSalesforceを個人用9227で開いてしまった。ブラウザ操作の最初に必ずこの表を確認する。グローバルCLAUDE.mdにも一行追加済み。

**2026-11-03 判明(9231の中身)**: `~/.chrome-profiles/dentsu-work-bot` は複数プロファイルを持つ。Profile 1=dentsu.co.jp(Salesforce/SSOのCookieあり)、Profile 12=maxakisan@gmail.com(個人)。起動時に `--profile-directory` を付けていなかったため、最後に使った Profile 12(Gmail)が開き、SFのSSOが通らず `sfpersonalfailover` が全件失敗していた。ユーザーが閲覧に使ってしまったのもこの個人プロファイル側。
- 対処: `download_all_reports.js` の起動コマンドに `--profile-directory="Profile 1"` を追加(バックアップ `_bak_20261103.js`)、Local Stateの last_used を Profile 1 に変更(`Local State.bak_20261103`)。
- 未対処: `ensure_bot_chrome.sh`(botchrome9231)、teams_cli/outlook_cli の lib.js は `--profile-directory` 未指定。last_used頼み。Profile 12 を開くと再発する。
- 普段の閲覧は通常のChrome(Dockから起動、プロファイルmaxakisan)で行う。9231は画面に出さない。関連: [[sf_reports_qbr_download_automation]]

**2026-11-04 ChatGBC(ChatGPT Skill)の反映先ブラウザ(ユーザー指示)**: 会社MacのChatGBC関連スクリプト(`weekly_salesforce_update.sh`、`monthly_update_company.sh`、`weekly_credential_update.sh`)は、ChatGPT用を専用の9224(chatgpt-bot)ではなく **dentsu.co.jpアカウントの共有ブラウザ9226** に変更した(9226でchatgpt.comにmasaki.nakamura@dentsu.co.jpでログイン済みを確認)。9224のensure起動処理は削除。バックアップ `*.bak_20261104b`。個人Macの `monthly_update.sh` は9229(chatgpt-work-bot、会社ChatGPT Enterprise)のまま。

**2026-11-05 注意(会社Mac 9226)**: 共有ブラウザで `Page.setDownloadBehavior` を使うと、同時に動くSalesforceパイプライン(download_all_reports)のDLを横取りする(1本が作業フォルダに入り、再試行で救済された)。DLが必要でもこのAPIは使わず、画面表示かXHR応答から値を取る。パイプラインの実行時間帯(平日9:00頃〜)は共有ブラウザの操作を避ける。

**2026-11-13 追加(会社Mac)**: 9232 = `~/.chrome-profiles/globalq-bot` = **Global Q共有アカウント**(globalq@dentsu.co.jp)。Viva Engage「こちらGlobal Q編集部」のGlobal Q名義投稿用。手順は [[globalq_4koma_publish_workflow]]。使い終わったらタブを閉じる(ウィンドウは残す)。

**2026-11-16 指摘(厳守)**: 香港広告事情のGlobal Q告知で、9232がGlobal Q名義と上の表に既にあるのに、私が「9226は中村名義だから名義が違えばユーザーに依頼」と案内した。ユーザー『どのブラウザをどのアカウントで開いているか自分で覚えて整理して』。**Global Q関連(Viva Engage投稿・globalonedentsuのList4/List5)は最初から9232**。作業前に `curl localhost:<port>/json` のupn(`upn=…`)で実アカウントを確認し、この表に無い/違うときは表を更新する。

**2026-11-19 追記(会社Mac)**: 会社MacでもTimeTree(個人Gmail)は **9230(maxakisan-bot)** を使う。TimeTreeにログイン済み(ユーザーが手動ログイン)。追加用スクリプト `~/MusicTranscribe/web/tt_add_9230.js`(`node tt_add_9230.js YYYY-MM-DD "題名"`、🏠カレンダー終日)。起動は `open -na "Google Chrome" --args --remote-debugging-port=9230 --user-data-dir=$HOME/.chrome-profiles/maxakisan-bot --window-position=-2500,-2500`。

**2026-11-26**: 9231にウィンドウが1枚も無いと playwright の connectOverCDP が "Browser context management is not supported" で失敗する。`open -g -na "Google Chrome" --args --remote-debugging-port=9231 --user-data-dir=$HOME/.chrome-profiles/dentsu-work-bot --profile-directory="Profile 1" --window-position=-2500,-2500 about:blank` で1枚開いてから接続し、最後の1枚は閉じない。

**2026-11-29 指摘(厳守・最優先)**: 「かならず1つのアカウントで1つのブラウザにして」。個人Gmail系の作業(YouTube МФК PHOTOS、Gmail、FB公式ページ、**mowphotoclubへのFB投稿**、公式サイトWP)はすべて **9227だけ**。mowphotoclub専用の9240は廃止して閉じた(11/29、プロファイルは残置)。11/8の「9240で投稿」手順は無効。mowphotoclubは9227内でFBのアカウント切替/ログインで扱う。ログインや確認を頼むときは9227のウィンドウを画面前面に出す。

**2026-11-29 訂正(上の同日の記述より優先)**: 本人「mowphotoclubは別ブラウザで良かった」。FBのmowphotoclubは別アカウントなので **9240(mowphotoclub-bot)を使う**(11/8の手順は有効)。それ以外の個人Gmail系(YouTube・Gmail・FB公式ページ・WP)は9227の1つ。
本人指示(11/29、ログイン後)「次回からFacebookの投稿はこのブラウザ(9240)を使う」。

**2026-12-01 追記**: 個人MacのGmail個人アカウントのCopilot(copilot.cloud.microsoft、無料版)は **9227** にログイン済み。タイAI研修の録画で併用可(本人指示、出力に問題がない場合)。詳細は work_status/thai_ai_seminar_20261124。

## 2026-12-06 ユーザー指示(厳守): 個人Macのgmail系は9227の1ブラウザに統一
- gmailアカウントの作業(TimeTree・freee・ミツモア・muse・Amazon Photos・**Facebook**)は、すべて個人Macの **9227(timetree-bot)** で行う。Facebookは特例でgmailアカウント扱い。
- **9230(maxakisan-bot)は個人Macでは使わない**(12/06に停止)。Facebookは9227でログイン済みを確認。`muse_lib.js` の個人Mac既定ポートを9227に変更。会社Macの9230は従来どおり。
- 返答では「gmailブラウザ」と呼ぶ。

**2026-12-16 追加(会社Mac d14461)**: 9233 = `~/.chrome-profiles/dentsu-com-bot` = **旧 masaki.nakamura@dentsu.com(別テナント)** 専用。Outlook/Teams(dentsu.com側)の確認用。`OUTLOOK_ACCOUNT=com outlook list` で接続(lib.jsで切替)。dentsu.co.jp(9226)に混ぜない。ログインはユーザーが手動(MFA)。

**2026-12-17 指摘(厳守)**: 1アカウント=1ブラウザ=**1ウィンドウ**で複数タブ。新しいタブは既存ウィンドウに開く(`newWindow`・起動中プロファイルへの`open -na ... URL`で2枚目を作らない)。作業後に `Browser.getWindowForTarget` でウィンドウが1枚か確認。2026-12-17に会社Mac 9226が2枚になっていた(原因未特定。`restore_on_startup`設定のため一度2枚になると再起動後も残る)→2枚目のタブを1枚目へ開き直して統合。

**2026-12-17 本人の普段のChrome(会社Mac)**: botブラウザだけ起動中だとDockのChromeを押しても画面外のbotが前に出て「自分のブラウザが見えない」になる。`open -na "Google Chrome"`(引数なし)で普段のChromeを起動する。
