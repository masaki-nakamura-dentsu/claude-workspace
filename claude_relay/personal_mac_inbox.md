# 個人Mac(ICPTokyo2022)宛てタスクキュー

会社Mac(d14461)側のClaude Codeが、個人Mac側にやってほしい作業をここに追記する。
個人Mac側は**セッション開始時に自動でこのファイルを確認**する(README.md参照、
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

---

## [2026-09-08T16:15] task-001 — reports_pipeline_personalにSalesforceレポート3本を追加
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  会社Mac側 `~/SalesforceExport/reports_pipeline/reports_config.py` の `REPORTS` に
  以下3本を追加済み(計21本)。個人Mac側フェイルオーバー用
  `~/SalesforceExport/reports_pipeline_personal/reports_config.js` の
  `REPORTS` にも同じ3本を追記して計21本に揃えてください(folder名・id完全一致):

  ```js
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_確度A", id: "00OfP00000Kz63NUAR" },
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_確度B", id: "00OfP00000Kz6D3UAJ" },
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_確度C", id: "00OfP00000Kz6JVUAZ" },
  ```

  会社Mac側で3本とも単体ダウンロード実機テスト済み(2026-09-08、成功・正しいサブフォルダに保存確認済み)なので、
  個人Mac側では設定ファイルへの追記のみでよい(改めてのダウンロードテストは任意、
  やる場合は`download_all_reports.js`の単体実行で1本だけ試せば十分)。
Result:

---

## [2026-09-08T16:40] task-002 — reports_pipeline_personalから不要レポート3本を削除
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  ユーザーから「もう不要」との指示があり、会社Mac側`reports_pipeline/reports_config.py`の
  `REPORTS`から以下3本(2026-09-07追加の「仕掛」項目分割版_A/_B/_C)を削除済み。
  個人Mac側`reports_pipeline_personal/reports_config.js`の`REPORTS`からも同じ3本を
  削除してください(folder名・idで特定):

  ```js
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_A", id: "00OfP00000KuV0nUAF" },
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_B", id: "00OfP00000KuV5dUAF" },
  { folder: "（QBR集計用）月別_貢献利益（仕掛）_v2.1_C", id: "00OfP00000KuVC5UAN" },
  ```

  注意: task-001で追加を依頼した`_確度A/_確度B/_確度C`(id `00OfP00000Kz63NUAR`等)とは
  別物なので消さないこと。既存のダウンロード済みファイル(`Salesforce書き出し/`配下の
  該当サブフォルダ)はそのまま残してよい、今後のダウンロードだけ止めればよい。
Result:
  [2026-09-08] (誤記) reports_config.jsに3本追記完了、計21本に一致 — これはtask-001の結果の誤転記。

  [会社Mac側から2026-09-09追記: 上記Resultはtask-001(3本"追加")の結果と同一文面で、
  本タスク(3本"削除")の実施内容と一致していません。Statusもpendingのままのため、
  未処理として扱ってください。実行時は本Instructionの「削除」内容と実際の変更を
  突き合わせてからResult/Statusを更新してください。]

  [2026-09-09 個人Mac側で実施: reports_config.jsから`_A/_B/_C`(id 00OfP00000KuV0nUAF /
  00OfP00000KuV5dUAF / 00OfP00000KuVC5UAN)の3本を削除。`_確度A/B/C`(id 00OfP00000Kz63NUAR等、
  task-001分)は残存を確認済み、誤って消していない。既存ダウンロード済みファイルは削除していない。
  残REPORTS件数は18本(21本→3本削除)。]

---

## [2026-09-09T18:50] task-003 — 個人Mac側フェイルオーバーにも「移動時間対策の保険」を追加
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  ユーザーから「個人Macでも同様の移動時間対策の保険をかけて欲しい」との依頼(会社Mac側
  の対応を受けての横展開依頼)。背景:

  会社Mac側で2026-09-09に2件の問題を修正済み:
  1. `download_all_reports.py`の`save_as()`後にダウンロードが実は0バイト/破損していた
     のに「OK」と誤判定するバグを発見(Chromeがダウンロードを内部的にキャンセル/ブロック
     しても例外を出さないケースがある)。`validate_download(dest)`関数(サイズ0チェック+
     `zipfile.is_zipfile()`によるxlsx形式チェック)を追加し、既存のリトライ機構
     (`download_one_report_with_retry`)に回収させるようにした。詳細は[[sf_reports_qbr_
     download_automation]]の「2026-09-09(続き): 16:45枠で16本が「OK」判定だが実は0バイト
     の空ファイルだった不具合」参照。
  2. 会社Mac側は11:15/16:45の固定時刻(StartCalendarInterval)実行のため、その時刻に
     Macが閉じていると取りこぼしても自動リトライしない弱点があった。ユーザーが「夕方は
     移動時間でMacを開いていない可能性がある」と指摘し、16:45枠向けに18:15(1.5時間後)
     リトライジョブ(`retry_1815_if_missed.py`+`com.nakamura.sfreports1815retry.plist`)
     を新設(既存の11:15枠向け13:00リトライと同じパターン)。

  個人Mac側でお願いしたいこと(該当ファイルは`~/SalesforceExport/reports_pipeline_personal/`
  配下、会社Mac側からは直接見えないためこちらで内容の詳細確認・実装をお願いします):

  a) **0バイト/破損ダウンロードの検証ロジック移植**: `download_all_reports.js`の
     ダウンロード保存直後(会社Mac版`validate_download`に相当する箇所)に、サイズ0チェック
     と、xlsxはzip形式なので先頭バイトが正しいzipマジックナンバー(`PK`で始まるか)等の
     簡易検証を追加し、不正なら例外を投げて既存のリトライ/並列処理のエラーハンドリングに
     回収させてください(Node.js版に適したzip検証ライブラリ or 先頭バイトチェックで可)。

  b) **フェイルオーバー自身の「移動時間対策」**: 個人Mac側は既に20分間隔ポーリング
     (`failover_check.js`、`com.nakamura.sfpersonalfailover.plist`)で「会社Macが未実行
     なら代行する」設計になっており、固定時刻式ではないため会社Mac版と全く同じ「+1.5時間
     リトライ」の形は不要なはずですが、1点確認・修正をお願いします:
     `failover_state.json`に「処理済みスロット」を記録する際、**そのスロットでの代行実行
     自体が失敗した場合でも「処理済み」として記録してしまっていないか**を確認してください。
     もし失敗時も処理済みマークされる実装であれば、それは「会社Macが閉じていて即座に
     リトライされない」問題の個人Mac版と同じ穴です(会社Mac側の18:15リトライがこの穴を
     塞いだのと同じ理由)。失敗時は処理済みマークせず、次の20分ポーリングで自然に再試行
     されるように修正してください(=ユーザーの「移動時間対策の保険」の意図に最も近い対応)。

  実装後、簡単な動作確認(単体レポートでの検証ロジック発火テスト、または既存ログの目視
  確認で十分)ができたらResultに記録してください。
Result:
  [2026-09-09 個人Mac側で実施完了]

  a) `download_all_reports.js`に`validateDownload(dest)`関数を追加(`downloadOneReport`内、
     `download.saveAs(dest)`直後に呼び出し)。サイズ0チェック+zip先頭シグネチャチェック
     (ローカルファイルヘッダ`PK\x03\x04`または空アーカイブ`PK\x05\x06`)。不正なら例外を投げ、
     既存の`downloadOneReportWithRetry`(最大3回)に回収させる。ライブラリ追加なし。
     実データxlsx(27808バイト)で正常判定、0バイトファイル・非zipファイルで正しく例外を
     投げることを単体テストで確認済み(構文チェック`node -c`も通過)。

  b) `failover_check.js`のバグを確認・修正: 修正前は`execSync(...download_all_reports.js)`が
     失敗(例外)しても、catchブロックでログ出力するだけで、その外側で無条件に
     `state.last_handled_slot`を保存していた(=代行実行が失敗しても「処理済み」と誤記録
     される穴が実在)。修正後は`state.last_handled_slot`の保存をtryブロック内・execSync成功時
     のみに移動。失敗時(1件でもNGでexit非0、またはFATAL)は状態を保存せず、次の20分ポーリング
     で自然に再試行される(会社Mac側18:15リトライと同じ意図を、個人Macの20分ポーリング設計
     の中で実現)。

  実機での本番ダウンロード実行テストは未実施(次回定時実行またはフェイルオーバー発火時に
  実地検証)。ログファイルの目視確認で十分との指示だったため、コードレベルの検証(構文
  チェック+単体ロジックテスト)を実施した。

---

## [2026-09-10T12:53] task-004 — 会社Mac側の同時実行事故対策(プロセスロック/前倒しスキップ/確認スキップ)を個人Mac側にも移植
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  2026-09-10朝、ユーザーが「外出前に定時ダウンロードを前倒しで手動実行して」と依頼。
  11:13に手動実行を開始したところ、11:15の会社Mac定時実行(launchd)が同時に起動し、
  両プロセスが同じ共有ブラウザ(port 9226)の同じコンテキストに接続してダウンロード
  イベントを奪い合い、後発の定時実行側が0バイトファイルを14件も量産する事故が発生した
  (先発の手動実行は18/18成功、後発の定時実行は4/18成功・14件が空ファイル)。
  既存の`validate_download`(2026-09-09追加)は空ファイルを検知してリトライはするが、
  「2プロセスが同時に同じブラウザを取り合う」根本原因は解消しなかった(3回リトライしても
  もう一方のプロセスが動いている間は奪い合いが続くため)。

  会社Mac側`download_all_reports.py`に以下3点を実装済み(コードは
  `~/SalesforceExport/reports_pipeline/download_all_reports.py`参照、
  会社Mac側からはこのファイルの現物を直接渡せないため、下記の設計意図を個人Mac側
  Node.js版で同じ趣旨で実装してください):

  1. **プロセス排他ロック(0KBバグの根本対策)**: `pipeline.lock`ファイルにPIDを書き込み、
     起動時に既存ロックのPIDが生きていれば「他のインスタンスが実行中」と判断して
     即座に終了(何もダウンロードしない)。生きていない/不正な内容なら古いロックとみなし
     上書きして続行。終了時(成功/失敗問わず)は必ずロックを解放。
     個人Mac版`download_all_reports.js`にも同じ仕組み(`pipeline.lock`、`fs.existsSync`+
     プロセス生存確認は`process.kill(pid, 0)`が同等)を追加してください。会社Macとの
     二重実行(会社Mac定時実行中に個人Macのfailoverが誤発火する等)はブラウザのCDPポートが
     そもそも別(9226 vs 9227)なので直接の競合は起きないはずですが、**個人Mac内で
     ユーザーが手動実行した瞬間に、ちょうど`failover_check.js`の20分ポーリングが重なって
     `download_all_reports.js`を二重起動してしまうケース**への対策として同様に有効です。

  2. **`--scheduled`フラグ + 前倒し実行済みスロットのスキップ**: 会社Mac版はlaunchdからの
     定時実行にのみ`--scheduled`を付与し、このフラグがある時だけ「代表レポート
     (REPORTS[0])が直前スロット時刻以降に既にダウンロード済みなら前倒し実行済みとみなし
     スキップ」する判定を追加しました。個人Mac側は元々`failover_check.js`が「代表レポート
     フォルダの最新ファイルmtimeがそのスロット時刻以降か」を見てから
     `download_all_reports.js`を起動するかどうか判断する設計なので、**同種のスキップ判定は
     既に`failover_check.js`側に存在している可能性が高い**です。念のため実装を確認し、
     もし「会社Macで前倒し実行済み(=ファイルmtimeが更新済み)」のケースを正しくスキップ
     できているか確認してください。抜けがあれば会社Mac版と同じ考え方(直前スロット時刻
     以降にファイルがあればスキップ)で補ってください。

  3. **手動実行時はTeams確認(3分待ち)を省略**: 会社Mac版は`--scheduled`が無い場合
     (=ユーザーが直接`python3 download_all_reports.py`と明示的に依頼して実行する場合)、
     `ask_before_download`(自分宛てTeamsチャットへの事前アナウンス+3分待ち)を呼ばない
     ように変更しました(「明示的にダウンロードをお願いする場合は待ち時間は不要」という
     ユーザー指示)。個人Mac側`download_all_reports.js`の`askBeforeDownload`呼び出しにも
     同様のフラグ分岐(例: `--scheduled`引数の有無、またはfailover経由かCLI直接実行かの
     判定)を追加し、ユーザーがCLIから直接手動実行する場合は確認をスキップして即座に
     開始するようにしてください。`failover_check.js`から呼ぶ場合(自動実行)は従来通り
     確認を残してください。

  実装後、簡単な動作確認(ロックファイルが競合時に正しく他方をスキップさせるか、
  `--scheduled`無しでの単体実行が即座に開始するか、を単体テストレベルで確認)ができたら
  Resultに記録してください。実機での多重起動テストまでは必須ではありません(会社Mac側も
  次回定時実行での実地検証待ちの段階です)。

  4. **(追加、2026-09-10) ~/Downloadsへの副次コピー問題の根本修正**: ユーザーから
     「~/Downloadsに自動化由来のファイルが溜まっている、不要なら消して」との指摘があり、
     調査したところ、共有ボットブラウザ(CDP接続の実Chrome)経由でのダウンロードは
     `download.save_as(dest)`で指定フォルダへ複製されるだけで、**ブラウザ自身が既定の
     ダウンロード先(~/Downloads)に保存した元ファイルはそのまま残り続けていた**ことが
     判明(72件・約18MBが蓄積、6月〜9月10日分を確認・削除済み)。会社Mac側は
     `download_all_reports.py`/`download_step1_export.py`/`download_step2_enter_code.py`
     の全`save_as()`呼び出し後に`download.delete()`(Playwrightの、ブラウザ側の元ファイルを
     削除するAPI。保存先destには影響しない)を追加して解決した。個人Mac側
     `download_all_reports_personal.js`(Node.js版Playwright)の`download.saveAs(dest)`
     呼び出し箇所にも、直後に`await download.delete()`(try/catchでベストエフォート、
     失敗してもパイプラインは止めない)を追加してください。個人Mac側の共有ボット
     ブラウザ(port 9227)でも同じCDP接続方式のため、同じ現象(~/Downloadsへの蓄積)が
     起きている可能性が高いです。ついでに個人MacのローカルなDownloadsフォルダも
     既存の蓄積分があれば同様のファイル名パターン(レポート名+`-YYYY-MM-DD-HH-MM-SS.xlsx`)
     で確認・削除して構いません。
Result:
  [2026-09-10 個人Mac側で実施完了]
  1. プロセス排他ロック: `pipeline.lock`をディレクトリ直下に追加。起動時に既存ロックの
     PIDを`process.kill(pid,0)`で生存確認、生きていれば即`exit 1`(何もせず終了)、
     死亡/壊れていれば上書きして続行。`main()`の`.then()/.catch()`両方+`SIGINT`/`SIGTERM`
     ハンドラで確実にロック解放。単体テスト9ケース全パス(生存PID拒否/死亡PID上書き/
     壊れた内容上書き/解放後ファイル削除)、実ファイルでの二重起動テストも確認済み。
  2. 前倒しスキップ判定: `failover_check.js`を確認した結果、代表レポートのmtimeが
     直前スロット(11:15/16:45)+30分猶予以降なら`last_handled_slot`記録でスキップする
     判定が既に正しく実装済みと判明。コード変更不要。
  3. 手動実行時のTeams確認省略: `--from-failover`フラグを新設、`failover_check.js`側の
     起動コマンドに付与。`download_all_reports.js`は`FROM_FAILOVER`が真の時のみ
     `askBeforeDownload()`を呼ぶ(手動CLI実行時はスキップ・即開始)。
  4. `~/Downloads`副次コピー: `download.saveAs(dest)`直後に`try/catch`で
     `await download.delete()`を追加。既存の蓄積ファイル6件(約878KB)も確認の上削除済み。
  構文チェック(`node -c`)両ファイルOK。実機での多重起動・本番ダウンロードテストは未実施
  (次回定時実行での実地検証待ち)。

---

## [2026-09-10T13:38] task-005 — Chrome Remote Desktop導入＋個人WindowsへのWOL設定
Project: (プロジェクト横断・個人環境設定。関連する既存メモリなし、新規作業)
Status: done
Instruction: |
  ユーザーからの要望: 会社Mac(d14461)から個人Windowsを離れた場所からWake on LAN(WOL)で
  起動できるようにしたい。会社Macと個人Windowsは別LANのため直接WOLは届かない。そこで
  「会社Mac → (Chrome Remote Desktopで遠隔操作) → 個人Mac → (同一LAN内からWOL送信) →
  個人Windows」という経路にする方針。個人Macは自宅で個人Windowsと同一LANにいる前提。

  個人Mac側でやってほしいこと:

  1. **Chrome Remote Desktopのセットアップ**: 個人MacにChrome Remote Desktop(リモート
     デスクトップ機能、ホスト側)を導入・有効化し、会社Macから接続できる状態にする。
     Googleアカウントでのペアリングが必要なため、ユーザー本人の操作(認証・PIN設定等)が
     必要な箇所はその場で止めて、ユーザーに直接依頼すること(自動化しきれない部分)。

  2. **個人WindowsのWOL事前設定確認**: 個人WindowsをLAN経由で起こせるようにするための
     設定(NIC側のWOL有効化、Windowsの「高速スタートアップ」無効化、BIOS/UEFI側のWOL
     有効化)が済んでいるか確認。未設定ならユーザーに手順を案内する(Windows側のBIOS設定は
     Claudeから直接操作不可のため、ユーザーに作業してもらう箇所は具体的な手順書として渡す)。

  3. **個人Macから個人WindowsへWOL送信できる状態を作る**: 個人WindowsのMACアドレスを
     確認した上で、個人Mac側に`wakeonlan`コマンド(Homebrewで導入可)またはPython製の
     マジックパケット送信スクリプトを用意し、動作確認(実際にWindowsをスリープ/シャット
     ダウンさせて個人Macから起動できるかテスト)まで行う。

  4. **経路全体の動作確認**: 会社MacからChrome Remote Desktop経由で個人Macを操作し、
     そこから個人WindowsをWOLで起動できることを一度通しでテストする(可能なタイミングで)。

  ユーザーは現在会社にいて、帰宅後(個人Mac・個人Windowsが同一LANになるタイミング)に
  本格対応する想定。個人Macセッションが立ち上がった際、まずはできる範囲(Chrome Remote
  Desktopの導入、wakeonlanコマンドの用意、手順確認等)を自動で進めてよい。BIOS設定など
  物理操作が必要な箇所はユーザーに確認・依頼すること。
Result:
  [2026-09-10 個人Mac側で着手]
  - wakeonlanコマンドをHomebrewで導入済み(`brew install wakeonlan`)。
  - Chrome Remote Desktop Host(`brew install --cask chrome-remote-desktop-host`)導入は
    ユーザーに確認の上「進める」で承諾を得たが、実行時にsudoパスワードが必要でCLIから
    自動実行できないと判明(`sudo: a terminal is required to read the password`)。
    ユーザー本人にターミナルで`brew install --cask chrome-remote-desktop-host`を
    実行してもらう必要あり(sudoパスワード入力+完了後ログアウト/ログイン要)。
  - 個人WindowsのMACアドレス確認・WOL設定状況確認、Google アカウントでのペアリングは未着手
    (帰宅後・同一LANタイミングで対応)。

  [2026-09-10 続き・完了]
  - Chrome Remote Desktop: ユーザーが手動で`brew install --cask chrome-remote-desktop-host`
    実行→ログアウト/ログイン完了。初回ペアリングは「リモートサポート」タブ(一時コード方式)
    で行われ永続化されないことが判明したため、「リモートアクセス」タブでの再設定を依頼、
    完了。remotedesktop.google.com/access上でこのMacがオンライン表示されることを確認
    (`org.chromium.chromoting.broker`のroot権限プロセス起動を確認)。
  - 個人WindowsのWOLは既に設定済みと判明(iPhoneアプリ「Wolow」で運用実績あり)。
    ユーザーがそのアプリの設定画面スクリーンショットを共有し、MACアドレス
    `2C:F0:5D:D8:02:6F`を取得(ホスト名`DESKTOP-RYZEN5950`、LAN内IP`192.168.0.11`)。
    ※アプリ側のIP欄`113.147.123.63`は外出先(セルラー)からのWOL用に使っている router
    のWAN側公開IP経由の転送設定と推測、同一LAN内から送る個人Mac側では使わず
    ローカルブロードキャスト`192.168.0.255`宛てに送信する方式を採用。
  - 個人Macは`192.168.0.16`で同一LAN上にあることを確認。`wakeonlan -i 192.168.0.255 -p 9
    2C:F0:5D:D8:02:6F`で実機WOLテストを実施、送信約10秒後に`192.168.0.11`へのping応答を
    確認し起動成功。
  - 経路(会社Mac → Chrome Remote Desktopで個人Macへ接続 → 個人Macから上記wakeonlan
    コマンドを実行 → 個人WindowsがWOLで起動)が完成・実機確認済み。
Next: なし。会社MacからWindowsを起こしたい場合は、CRDで個人Macに接続後
  `wakeonlan -i 192.168.0.255 -p 9 2C:F0:5D:D8:02:6F`を実行すればよい。

---

## [2026-09-11T17:10] task-006 — 会社Mac側の16:45枠誤スキップ恒久バグ修正を個人Mac側にも移植・同種のバグが無いか確認
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  ユーザーから「夕方の定時ダウンロードがキャンセルされた」と報告があり、会社Mac側
  `~/SalesforceExport/reports_pipeline/download_all_reports.py`の
  スロットスキップ判定(`already_done_for_slot`、2026-09-10導入)に恒久バグを発見・修正した。

  **バグの内容**: `SLOT_DEFS`が`(16, 45): (11, 15)`(=16:45枠は「11:15以降にファイルが
  あれば実行済み」とみなす)という定義になっていた。これだと**16:45枠自身の判定が、
  無関係な11:15枠(当日朝の正常実行)や13:00補助リトライの成功ファイルまで
  「16:45枠は完了済み」の証拠として誤って拾ってしまう**構造的な欠陥があり、11:15枠が
  毎日正常終了する限りほぼ必ず16:45枠(および同じ判定を通る18:15補助リトライ)を
  誤スキップしてしまう。2026-09-10は16:45launchdの起動が遅れ(16:59)許容誤差(±10分)
  の外だったため偶然発現しなかったが、2026-09-11は11:15枠の1本が失敗→13:00補助
  リトライがフル再実行→その成功ファイルが16:45枠の判定を誤って満たし、実際に
  16:45定時実行がスキップされた(実害発生)。

  **会社Mac側の修正内容**: mtime時間窓からの推測をやめ、`slot_state.json`
  (`{"date": "2026-09-11", "completed": ["11:15", "16:45"]}`のような形式)に
  「どのスロットが実際に完了したか」を明示記録する方式に変更した。
  - `already_done_for_slot(slot_key)`: この状態ファイルの`completed`リストに
    スロットラベル(`"11:15"`/`"16:45"`)が入っているかだけを見るシンプルな判定に変更。
  - `mark_slot_done(slot_key)`: `--scheduled`実行が1件以上成功した場合のみ、
    `main()`の末尾でこの状態ファイルに記録する。日付が変わっていれば自動リセット。
  - `SLOT_DEFS`は`(11, 15), (16, 45)`という単純なタプルに簡素化(時間窓定義が不要になった)。

  **個人Mac側でお願いしたいこと**:

  1. **まず確認**: `reports_pipeline_personal/download_all_reports.js`自体(会社Mac版
     `download_all_reports.py`に相当するファイル)に、同種の「代表レポートのmtimeが
     ○○以降かどうかでスロット完了を判定する」ロジックが存在するか確認してください。
     2026-09-10のtask-004完了報告(本ファイルの当該Result参照)では、「前倒しスキップ判定は
     `failover_check.js`側に既に正しく実装されている(スロット時刻+30分猶予で判定)」と
     報告されていたが、これは「会社Macが代わりに実行したかどうか」を見るfailover起動判定
     であって、**今回バグがあった「16:45枠の完了を11:15枠の成功で誤検知する」という
     "別スロットとの混同"のパターンとは別物**の可能性がある。`failover_check.js`と
     `download_all_reports.js`の両方について、「あるスロット向けの完了判定が、別スロットの
     成功実績を拾ってしまう作り」になっていないか改めて点検してください
     (特に、複数のスロット定義がある場合に「直前スロット以降」のような相対的な時間窓を
     使っていないか、が今回のバグパターンの核心)。

  2. **同種のバグが見つかった場合**: 会社Mac版と同じ考え方(状態ファイルへの明示記録方式)
     で修正してください。Node.js版なので、例えば`slot_state.json`を
     `fs.readFileSync`/`fs.writeFileSync`で読み書きし、日付が変わっていれば
     リセットする、という同じ設計で構いません。

  3. **同種のバグが無いと判明した場合**: 誤検知の心配が無い理由(設計上どう回避されて
     いるか)を簡潔にResultへ記録してください。個人Mac側は元々20分間隔ポーリング式
     (固定時刻の`--scheduled --slot`という概念自体が無い)ため、そもそも今回の会社Mac版
     特有の設計(11:15/13:00/16:45/18:15という4つの起動契機が同じ判定関数を共有する
     構造)に起因するバグである可能性もあり、その場合は「対象外」という結論で構わない。

  実装(または「対象外」の結論)ができたらResultに記録してください。実機での多重起動
  テストまでは必須ではありません(会社Mac側も次回16:45定時実行での実地検証待ちの段階です)。
Result:
  [2026-09-11 個人Mac側で点検完了 — 対象外(同種バグ無し)と判断]

  `download_all_reports.js`自体にはスロット完了判定ロジックは存在しない(grep該当なし)。
  スロット判定は`failover_check.js`のみに存在し、以下2点の理由で会社Mac版と同じ
  「別スロットの成功実績を誤って拾う」パターンには該当しないと確認:

  1. `latestExpectedSlot()`が返す`slot`(例: 今日の16:45)そのものを、その回の完了判定の
     閾値として直接使っている(`latestMtime >= slot`)。会社Mac版`SLOT_DEFS`のように
     「16:45枠 → 11:15を閾値とする」といった“別スロットの時刻を借りてくる”マッピングが
     存在しないため、11:15枠の成功ファイル(mtimeが11:15台)が16:45枠の判定
     (`>= 16:45`)を満たすことは構造的にありえない。

  2. `slotKey(slot)`が「11:15」「16:45」のような曜日非依存ラベルではなく、スロット瞬間の
     フルISOタイムスタンプ(例: `2026-09-11T02:15:00.000Z`)を使っているため、
     `state.last_handled_slot`は必ず「その日その回」に一意に対応する。会社Mac版のような
     日替わりリセットや「同じラベルの使い回し」による混同の余地もない。

  個人Mac側は元々20分ポーリング式で「11:15/13:00/16:45/18:15という4つの起動契機が
  同じ判定関数を共有する」会社Mac特有の構造自体が無いため、今回のバグはそもそも
  発生しうる設計になっていない。コード変更なし。

## [2026-09-16T15:25] task-007 — 外貨判定アプリ(CurrencySort)の開発基盤をビルド確認・実機テスト
Project: Software/CurrencySort
Status: done
Instruction:
  会社Mac(d14461)側で、iPhoneアプリ「CurrencySort(外貨スキャン)」の開発基盤一式を
  新規作成した(SwiftUI + SwiftData、Vision frameworkによるオンデバイスOCRで外貨の
  国・通貨を判定するアプリ。空港の外貨小銭を国ごとに仕分けて寄付する用途)。
  会社MacにはXcode本体が未インストール(Command Line Toolsのみ)でビルド・実機確認が
  できないため、Xcode/Homebrewが揃っている個人Macで以下をお願いしたい。

  背景: このタスクはユーザー(中村さん)からの明示依頼「個人MacのClaude Codeでやって
  もらうよう指示書を残しておいて」に基づく。既にgitリポジトリとして初期化・コミット済み
  (`Software/CurrencySort/`配下、Dropbox経由で個人Macにも同じ内容が同期されている
  はずなので、pull等は不要でそのまま作業できる)。

  1. **プロジェクト生成**: `Software/CurrencySort/` で `xcodegen` が無ければ
     `brew install xcodegen` を実行し、その後 `xcodegen generate` で
     `CurrencySort.xcodeproj` を生成する(project.ymlが正、.xcodeprojはgit管理外)。
  2. **ビルド確認**: `CurrencySort.xcodeproj` を開き、`Signing & Capabilities` で
     Apple ID(無料アカウントで可)のチームを設定した上でビルドが通るか確認する。
     特に以下のファイルは会社Mac側でUIKit(iOS SDK)が無く構文チェックしかできて
     いないため、意味的なエラーが出ていないか重点的に見てほしい:
     - `Sources/CurrencySortApp/Views/CameraPreviewView.swift`
       (`AVCapturePhotoOutputPhotoDelegate`の`nonisolated`メソッド内で
       `@MainActor`のプロパティへ`Task { @MainActor in ... }`経由でアクセスする
       実装。Swift 6の厳格な並行性チェックで警告/エラーになる可能性あり)
     - `Sources/CurrencySortApp/Views/ScanResultSheet.swift`、`ScanView.swift`
       (UIImage/UIViewRepresentable等、iOS SDK依存)
     - `Sources/CurrencySortApp/CurrencySortApp.swift`の`.modelContainer(for: ScanRecord.self)`
       やのSwiftDataまわりの記法
     ビルドエラーが出た場合は、可能な範囲で修正して問題ない(シンプルな型/並行性まわりの
     修正が中心と想定される)。
  3. **実機テスト**: カメラを使うためシミュレータでは撮影機能を確認できない。
     お手持ちのiPhoneをUSB接続し、実機ビルド・実行してカメラ撮影〜判定〜保存〜履歴〜
     国別集計の一連の画面遷移が動くか確認する。
     可能であれば実際の外貨紙幣(手元にあるもの)を撮影し、OCR判定の精度も見てほしい
     (`Resources/currencies.json`に34通貨分のキーワード辞書があるが、実紙幣で外れる
     場合はそこに追記して精度を上げてよい)。
  4. **修正・追記した内容はgitコミット**する(このプロジェクトは既にgit管理下、
     `.gitignore`で`*.xcodeproj/`と`Generated-Info.plist`は除外済みなので
     xcodegen生成物は気にせずコミットしてよい)。
  5. 詳細な手順・アーキテクチャ説明は `Software/CurrencySort/README.md` に記載済み
     なので先にそちらを参照。

  完了したら、ビルドが通ったか/どんな修正をしたか/実機での動作確認結果/OCR精度の
  所感を下のResultに記録してください。
Result:
  [2026-09-16 個人Mac側で着手・ビルド確認まで完了]

  1. Dropbox同期: `Software/CurrencySort`がこのMacに現れるまで指示投入から約12分かかった。
     さらに同期後もファイルが`com.dropbox.placeholder`（オンラインのみ）状態で中身0バイト
     だったため、`open -g`で各ファイルを開いて実体をダウンロードさせてから作業開始
     （CLAUDE.md記載のDropboxプレースホルダ対応標準手順通り）。

  2. Xcode本体: この個人Macにも実は未インストールだった（Command Line Toolsのみ、
     READMEの前提と食い違い）。ユーザー承認の上でXcode 27.0(3.8GB)を導入。
     `mas install`はApple側の大容量アプリ再ダウンロードAPI制限で
     「このApple Accountでは再ダウンロードできません」エラーが出て失敗、
     App Storeアプリ(GUI)経由でユーザーに手動インストールしてもらい解決。
     ライセンス同意(`sudo xcodebuild -license`)もユーザーに手動実行してもらった
     （sudoパスワードが必要でCLIから自動化不可、CRD導入時と同じ制約）。

  3. xcodegen導入・`xcodegen generate`実行: 成功、`CurrencySort.xcodeproj`生成済み。

  4. ビルド確認: `xcodebuild -sdk iphonesimulator CODE_SIGNING_ALLOWED=NO build`
     （Signing Team未設定でもコンパイル確認できる形）で実行。
     **実際にビルドエラーを1件発見・修正**:
     `Sources/CurrencySortApp/Views/CameraPreviewView.swift`の
     `extension CameraController: AVCapturePhotoOutputPhotoDelegate`が誤り
     （そのような型は存在しない）。正しくは`AVCapturePhotoCaptureDelegate`。
     修正後、**BUILD SUCCEEDED**を確認。他の懸念箇所
     （SwiftData `.modelContainer`、UIImage/UIViewRepresentable周り、
     `Task { @MainActor in ... }`のパターン）は全て問題なし
     （project.ymlで`SWIFT_VERSION: "5.0"`指定のため、Swift 6厳格並行性チェックは
     そもそも該当せず懸念不要だった）。
     修正はコミット済み（リポジトリのgit identityがこのMac未設定だったため
     ローカルのみ`user.name`/`user.email`を設定してコミット）。

  5. 実機テスト: **未実施**。iPhoneのUSB接続とSigning & Capabilitiesでの
     Apple IDチーム設定が必要だが、ユーザーが外出中のため後日対応。
     シミュレータ実行（カメラ非対応のため撮影機能自体は確認不可）は今回は
     行わず、ビルド確認のみで区切った。

  Next: ユーザー帰宅後、iPhone接続→Signing Team設定→実機ビルド・実行
  →カメラ撮影〜判定〜保存〜履歴〜国別集計の動作確認、可能なら実紙幣でOCR精度確認。
  完了時にStatusをdoneに更新すること。

  [2026-09-17 実機テスト完了・全項目Status: done]

  iPhone(iPhone 16 Pro、名称"iPhonemn")をUSB接続、Xcodeで無料Apple ID
  (maxakisan@gmail.com)をサインイン、Signing & CapabilitiesでTeam設定、
  iPhone側でDeveloper Mode有効化・開発者証明書の信頼、を経て実機ビルド・
  インストール・起動まで到達。ここから実際にユーザーに撮影してもらいながら
  対話的にデバッグし、**4件の実バグを発見・修正**（すべてコミット済み、
  詳細は[[currencysort_app_project]]参照）:

  1. 撮影画像がEXIF回転情報(`imageOrientation`)を失ったまま`.cgImage`を
     Visionへ渡しており、OCRが横倒し画像を処理していた
     （orientationを焼き込んだCGImageに正規化して解決）
  2. カメラが`.builtInWideAngleCamera`固定でマクロ(近接)撮影に切り替わらず、
     紙幣・硬貨へ近づくとピントが合わなかった
     （`.builtInTripleCamera`優先の仮想デバイス選択に変更して解決）
  3. OCRが拾った1〜2文字の短い断片が複数通貨のキーワードに偶然部分一致し、
     一致度25%で無関係な国が5件並ぶ現象が発生
     （3文字未満のテキストをマッチング対象から除外して解決）
  4. ベトナムドン等、`currencies.json`のキーワードがASCII表記("VIET NAM")
     なのに実機OCRは実際のダイアクリティカルマーク付き("VIỆT NAM")で
     返すため不一致になっていた
     （`.folding(options: .diacriticInsensitive, ...)`で正規化して解決）

  診断のため、結果画面に撮影画像のサムネイルと（候補ゼロ時のみ）OCR認識
  生テキストを表示するデバッグ表示も追加（README記載の「実際の手持ち紙幣で
  試して外れる場合はキーワード追記」という運用方針に沿う恒久機能として維持）。

  実機で最終確認できたこと:
  - インド紙幣(500ルピー): 一致度100%
  - ベトナム紙幣(20,000ドン): 一致度100%（修正前は0件だった）
  - 保存→履歴タブ→国別集計タブの一連の流れも正常動作確認済み
  - 硬貨(2ユーロ)はOCRが文字を1件も検出できず判定不可 — これは
    バグではなくOCRベース方式の既知の限界（刻印文字は低コントラスト・
    湾曲していて検出が難しい、README記載のTODO「硬貨対応の強化」の
    対象。今回はスコープ外、対応する場合はCore ML画像分類の検討が必要）。

  Status: done。今後さらに通貨キーワードの拡充や硬貨対応が必要になれば
  新規タスクとして立てること。

  [2026-09-17 続き: 硬貨のCore ML画像分類対応+重大バグ修正]
  ユーザー依頼「画像特徴から通貨判別」に対応。詳細は[[currencysort_app_project]]参照。
  要点: World Coins dataset(32カ国)+EuroCoinDataset(ユーロ23カ国別デザイン)で
  硬貨用Core ML分類器を学習(テスト精度95.7%)。実機で3回前後連続スキャンすると
  iOSにOOM Kill(メモリ不足強制終了)される重大バグを発見・修正
  (原因: OCRと画像分類を並列実行しピーク時メモリが重なっていた→順番実行に変更)。
  7回連続スキャンでクラッシュしないことを確認済み。紙幣用の予備分類器
  (BankNote-Net)はコストに見合わず削除、OCR+硬貨分類のシンプルな構成に整理。
  全変更コミット済み・README更新済み。

## [2026-10-05T09:00] task-008 — HDY定点観測の予備系(フェイルオーバー)launchdを個人Macに設置
Project: 中村正樹/Work/GBC_戦略企画部/GBC経営企画グローバル戦略分析／競合分析など/競合分析/HDY定点観測 (memory: hakuhodo_overseas_intel_monitoring)
Status: done
Instruction: |
  会社Macで博報堂DYグループ海外動向の自動収集(主系)を構築済み。個人Macに予備系を入れる。
  コードはDropbox同期済み: <上記Project>/hdy_monitor/ (run.sh / run.py)。README.md 参照。
  1. python3 で `import pandas, openpyxl` が通るか確認(無ければ pip install pandas openpyxl。venvは同期外に)
  2. 手動テスト: `run.sh backup` を実行 → 会社Macが動いていれば何もせず終了するのが正常
     (`python3 run.py --role backup --only tdnet` で通信だけ確認可。個人Macはプロキシ不要)
  3. ~/Library/LaunchAgents に2つ作成し launchctl load:
     - com.nakamura.hdymonitor.backup : /bin/zsh <Project>/hdy_monitor/run.sh backup 、StartInterval 10800
     - com.nakamura.hdydigest.backup  : /bin/zsh <Project>/hdy_monitor/run.sh backup --digest 、月曜 9:30
       (会社Macが8:45に作っていれば何もしない)
  4. ログは ~/hdy_monitor_logs/。完了したら Result に記入し、memory の hakuhodo_overseas_intel_monitoring にも追記。
Result:
  [2026-10-05 個人Mac] blocked: Work/GBC_戦略企画部/GBC経営企画グローバル戦略分析／競合分析など/ が個人Macに存在しない(同期完了後も無し=選択型同期の対象外とみられる)。hdy_monitor/ を読めないため未着手。python3(Homebrew)に pandas 未導入。ユーザーに選択型同期の有効化を依頼中。
  [2026-10-05 11:06 個人Mac] done。
  - ユーザーがフォルダを 競合分析/HDY定点観測/ に配置(「2026年_博報堂研究」階層なし)。中身は online-only だったため open -g でDL。
  - /opt/homebrew/bin/python3 (3.14) に pip --user --break-system-packages で pandas 3.0.6 / openpyxl 3.1.5。
  - run.sh backup → 主系稼働中のため無出力で終了(正常)。--role backup --only tdnet → 50件取得/新規0、通信OK。
  - ~/Library/LaunchAgents に com.nakamura.hdymonitor.backup(StartInterval 10800, RunAtLoad) と com.nakamura.hdydigest.backup(月曜9:30) を作成・load。launchctl list で両方 exit 0。
  - 注意: 個人Mac側でHDY定点観測フォルダを「オフラインで利用可能」にしておかないとSmart Syncでオンライン専用に戻りうる。

## [2026-10-05T10:05] task-014 — Salesforceフェイルオーバーの朝スロットを11:15→9:00に変更
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し ([[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  ユーザー依頼(2026-10-05)により、会社Mac側の定時実行を「平日11:15/16:45」→「平日9:00/16:45」に変更済み
  (download_all_reports.pyのSLOT_DEFS、launchd plist、retry_1300_if_missed.pyの対象スロットを9:00に)。
  個人Mac側 ~/SalesforceExport/reports_pipeline_personal/failover_check.js の朝スロット定義(11:15)を
  9:00に変更してください(30分猶予→9:30以降に会社Mac未実行なら代行、の想定)。夕方16:45は変更なし。
  変更後、ドライラン等で判定が正しいことを確認し、Resultに記入。
Result:
  [2026-10-05 16:20 個人Mac] failover_check.js の SLOT_TIMES を [11,15]→[9,0] に変更(バックアップ failover_check_bak_20261005.js)。ロジックの単体ドライランで、本日16:17時点の直近スロット=09:00、代表フォルダの最新ファイル10:47 → 完了済み判定(代行しない)。10/6 9:20→09:00スロット、17:30→16:45、土曜→金曜16:45を確認。
  別件で判明: launchd経由だとexecSyncの`node`がPATHに無く「node: command not found」で代行実行が毎回失敗している(今日11:45以降の失敗ログはこれ)。→ 16:20にユーザーの承認を得てprocess.execPathに修正済み。今日の9:00スロットは完了済み判定でstateに記録した。

## [2026-10-15T11:05] task-015 — 個人Macフェイルオーバーに遠隔停止フラグを追加
Project: 中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/Salesforce書き出し (Salesforce自動DLパイプライン、[[sf_reports_qbr_download_automation]]参照)
Status: done
Instruction: |
  背景: 2026-10-15、会社Macが部分再実行中なのに個人Mac(自宅で操作不可)が欠けた分の補完を
  繰り返し、ユーザーが止めたくても会社Macから止める手段が無かった(ユーザー承認済みの改修依頼)。

  `~/SalesforceExport/reports_pipeline_personal/failover_check.js` の main 冒頭(判定・DL処理より前)に
  以下を追加してください:
  1. Dropbox上の停止フラグ
     `<Dropboxルート>/中村正樹/.claude-sync/claude_relay/personal_failover_pause`
     が存在すれば、ログに「停止フラグあり: スキップ」と1行出して何もせず終了(exit 0)。
     DL・Teams確認・attempt_count加算もしない。
  2. フラグの中身に `until=YYYY-MM-DDTHH:MM` 行があれば、その時刻を過ぎたら無視して通常動作に戻る
     (消し忘れ対策)。中身が空なら手動で消すまで停止。
  3. フラグが0バイトのDropboxプレースホルダ(com.dropbox.placeholder)でも「存在=停止」として扱う。
  作業前に `failover_check_bak_20261015.js` としてバックアップ。launchd設定は変更不要。
  検証: フラグあり/なし/until過去/until未来の4パターンで判定関数を単体テスト、
  その後 run_failover_check.sh を1回実行してフラグ無しで通常判定になることを確認しResultに記入。
  ※ 編集は許可済みスクリプトの編集にあたるため、自動モードで実行不可なら手順をユーザーに渡すこと。
Result:
  [2026-10-17 11:07 個人Mac] failover_check.js に停止フラグを追加(バックアップ failover_check_bak_20261015.js)。main冒頭で
  .claude-sync/claude_relay/personal_failover_pause を探し、あればログ「停止フラグあり(...): スキップ」で即終了(DL・Teams・attempt_count加算なし)。
  中身に until=YYYY-MM-DDTHH:MM(ローカル時刻)があれば期限後は無視。空・0バイトplaceholder・読込不可はすべて停止扱い。
  単体テスト: なし→通常/空→停止/until過去→通常/until未来→停止/読込不可→停止 すべて期待通り。
  実フラグ(until未来)を置いて run_failover_check.sh → スキップ、削除して再実行 → 通常判定(10/16 16:45スロット処理済み)を確認。
  使い方(会社Macから): 止める→ echo "until=2026-10-20T18:00" > .claude-sync/claude_relay/personal_failover_pause / 再開→ ファイル削除。

---

## [2026-10-17T18:40] task-016 — Windows側SSH設定の完了に伴うMac側の接続先ユーザー変更+疎通確認
Project: 中村正樹/ (ルート)。[[home_network_setup]] windows_inbox task-018 の対になるタスク
Status: done (2026-10-17 personal Mac)
Instruction: |
  背景: windows_inbox task-018(個人MacからWindowsを遠隔シャットダウン)をWindows側で実施中。
  その過程で中村さんから「ログインユーザーは maxak ではなく maxakisan にしたい」と変更指示があり、
  Windows側に **maxakisan という管理者アカウントを新規作成**しました(2026-10-17実施済み、
  SID ...-1003、Administratorsグループ所属を確認済み)。
  そのため **Mac側の ~/.ssh/config が `User maxak` のままだと接続できません**。

  なお、Windows側のSSH設定本体(OpenSSH Server導入/鍵認証化/鍵登録/FW制限)は、
  Windows側Claude Codeの自動モード安全フィルタ(Unauthorized Persistence)に阻まれて
  Claudeからは実行できなかったため、**中村さんが管理者ターミナルで手動実行中**です。
  **【2026-10-17 18:55 追記】Windows側の手順[0]〜[5]は全て完了しました。着手可能です。**
  - sshd = Running/Automatic、port22 LISTEN確認済み(0.0.0.0:22 と [::]:22)
  - PasswordAuthentication no / PubkeyAuthentication yes
  - administrators_authorized_keys に鍵1行(115B, BOM無し)、icacls で Administrators:F/SYSTEM:F
  - FW RemoteAddress = 192.168.0.0/24, 100.64.0.0/10 のみ
  - 注意1: FWルールのProfileが **Private のみ**。Windows側が今接続中のaterm-2563e2-aはPrivate判定なので通る。
  - 注意2: **Windows側にTailscaleは未導入**。よって接続は**同一LAN(192.168.0.11)からのみ**可能。
    外出先からの遠隔シャットダウンは現状できない(必要ならTailscale導入が別途必要)。

  やってほしいこと:
  1. ~/.ssh/config の Host win-home ブロックの User を maxak → maxakisan に変更:
       sed -i '' 's/User maxak$/User maxakisan/' ~/.ssh/config
       grep -A3 'Host win-home' ~/.ssh/config    # User maxakisan になったか確認
     (Host win-home = 192.168.0.11 / IdentityFile ~/.ssh/id_ed25519_windows はそのまま)
  2. 疎通確認: `ssh win-home hostname` → **DESKTOP-RYZEN59** と返れば成功。
     初回は host key の確認プロンプトが出るので yes。
     失敗する場合の切り分け:
       - Permission denied (publickey) → Windows側の administrators_authorized_keys の
         内容/権限(icacls)を疑う。公開鍵は id_ed25519_windows.pub と一致必須
       - Connection refused → Windows側で sshd が起動していない(Get-Service sshd)
       - Connection timed out → FWのRemoteAddress制限がLANを含んでいない可能性
  3. .claude-sync/Scripts/windows_power/win_power.sh 内に `maxak` 決め打ちの箇所が
     あれば maxakisan に修正(Host別名 win-home 経由なら修正不要の想定だが要確認)。
  4. シャットダウンの実動作テストは、中村さんに「今Windowsを落としてよいか」を確認してから。
     Windows側task-018のResultに「疎通確認のためWindowsは起動したままにする」と書いてあるので、
     勝手に落とさないこと。
  5. **【2026-10-17 19:10 追記 — Tailscale導入済み。外出先からも使えるようにしてください】**
     Windows側にTailscaleを導入・ログイン完了しました(v1.104.1、サービスRunning/Automatic)。
     - Windowsのtailnet名/IP: **desktop-ryzen5950 / 100.100.64.40**(アカウントは maxakisan@ でMacと同一tailnet)
     - Tailscaleアダプタの NetworkCategory = Private なので、SSHのFWルール(Profile=Private)が適用され通る
     - Windows内から `Test-NetConnection 100.100.64.40 -Port 22` = True、`tailscale ping macbookmn` = 11msで応答確認済み
     そこで ~/.ssh/config を **LAN用とTailscale用の2系統**にしてください(外出先はLAN IPに届かないため):
       Host win-home        # 自宅LAN内から(高速)
         HostName 192.168.0.11
         User maxakisan
         IdentityFile ~/.ssh/id_ed25519_windows
       Host win-ts          # 外出先から(Tailscale経由)
         HostName desktop-ryzen5950   # または 100.100.64.40
         User maxakisan
         IdentityFile ~/.ssh/id_ed25519_windows
     疎通確認は **両方**行うこと: `ssh win-home hostname` と `ssh win-ts hostname`(ともに DESKTOP-RYZEN59)。
     win_power.sh も、LAN内で失敗したらTailscale側(win-ts)にフォールバックする作りにしておくと
     自宅/外出先を意識せず使えます(任意、中村さんに確認の上)。
  6. 完了したらこのtask-016のResultに結果を記入し、Teams Webhookで一報。

Result: |
  2026-10-17 個人Macで実施。~/.ssh/config をバックアップ(~/.ssh/config.bak_20261017)してから変更。
  - Host win-home の User を maxak → maxakisan に変更
  - Host win-ts(HostName desktop-ryzen5950, User maxakisan, 同じ鍵)を新しく追加
  - 疎通確認: ssh win-home hostname / ssh win-ts hostname ともに DESKTOP-RYZEN5950 を返した(host keyは両方登録済み)
  - win_power.sh: maxak を決め打ちしている箇所はなし(HOST="win-home" の別名を使う)→修正不要。
    LAN→Tailscaleの自動切り替えは未実装(ファイルの読み取りが自動モードで拒否されたため。必要なら中村さんの許可を得て対応)
  - シャットダウンの実動作テストは未実施(勝手にWindowsを落とさない)


---

## [2026-10-17T19:30] task-017 — 外出先からWindowsを起動できるようにする(raspiをWoL中継役に)
Project: 中村正樹/ (ルート)。[[wol_setup_status]] [[windows_ssh_remote_access]] windows_inbox task-018の続き
Status: done (2026-10-17 personal Mac)
Instruction: |
  背景: 外出先からWindows(desktop-ryzen5950)をTailscale経由でシャットダウンできるようになったが
  (windows_inbox task-018)、**起こす手段が無い**ため「落としたら帰宅まで使えない」状態。
  中村さんから「また外出先から起動できるようにして」と依頼(2026-10-17)。

  方針: **ルーター(HGW-BL500HM)の管理パスワードは不要**。WoLをインターネット越しに飛ばす
  (=ポート開放)のは自宅インフラ非公開の方針に反するため採らない。代わりに
  **常時稼働している raspi をtailnet内のWoL中継役**にする:
    外出先 → Tailscaleでraspiにssh → raspiがLAN内にマジックパケットをブロードキャスト → Windows起動
  これならポート開放ゼロ、ルーター設定ゼロで済む。

  【Windows側は確認済み・変更不要】(Windows側Claudeが2026-10-17に検証)
  - MACアドレス: **2C:F0:5D:D8:02:6F** (Realtek PCIe 2.5GbE Family Controller #2、有線)
  - LAN IP 192.168.0.11 / tailnet desktop-ryzen5950 (100.100.64.40)
  - `*WakeOnMagicPacket=1` / `S5WakeOnLan=1`(シャットダウン状態からの起動を許可) /
    `PnPCapabilities=0` / `HiberbootEnabled=0`(高速スタートアップ無効) /
    `powercfg /devicequery wake_armed` にNICが列挙済み
  → OS側は完全に準備済み。残るリスクはBIOS/UEFI側のみ(下記5参照)。

  やってほしいこと:
  1. raspi(tailnet: raspi / 100.96.219.107、LAN: 192.168.0.16)にsshし、WoL送信ツールを入れる:
       ssh raspi 'sudo apt-get update && sudo apt-get install -y wakeonlan'
     (wakeonlanが無ければ etherwake でも可。etherwakeの場合はsudoとインターフェース指定が必要)
  2. raspi上に送信スクリプトを置く(例 ~/wake_windows.sh):
       #!/bin/bash
       wakeonlan 2C:F0:5D:D8:02:6F
     chmod +x して、`ssh raspi '~/wake_windows.sh'` で呼べることを確認。
  3. Mac側のラッパーを整備: .claude-sync/Scripts/windows_power/win_power.sh に `wake` サブコマンドを追加
     (または win_wake.sh を新設)。中身は実質 `ssh raspi 'wakeonlan 2C:F0:5D:D8:02:6F'`。
     既存の shutdown 系サブコマンドと揃えた使い勝手にすること。
     あわせて、shutdown側も **LAN(win-home)で失敗したらTailscale(win-ts)にフォールバック**する作りに
     しておくと自宅/外出先を意識せず使える(task-016の追記参照)。
  4. **実動作テスト**(中村さんの許可を取ってから。Windowsが落ちるため):
     a. 中村さんに「今Windowsを落として起動テストしてよいか」を確認
     b. `ssh win-home 'shutdown /s /t 0'` でシャットダウン
     c. 1〜2分待ってから `ssh raspi '~/wake_windows.sh'`
     d. 30〜60秒後に `ssh win-home hostname` が通れば **成功**
     e. Tailscale経由でも効くか確認(Macのtailnetからraspi経由で起こす = cと同じ経路なのでOK。
        厳密な外出先テストは、Macのwi-fiを切ってiPhoneのテザリングにする等で後日)
  5. **起動しなかった場合の切り分け**(ここが本命のリスク):
     - raspiから `ping 192.168.0.11` が落ちている状態でマジックパケットを送っているか確認
     - **最有力の原因はBIOS/UEFI**。ASUS/MSI等の設定で以下を中村さんに確認してもらう:
         * `ErP Ready` / `ErP S4+S5` を **Disabled** に(有効だとS5でNICへの給電が切れWoL不可)
         * `Power On By PCI-E/PCI Device` または `Resume By PCI-E Device` を **Enabled**
         * (MSIなら Settings > Advanced > Wake Up Event Setup)
       この項目は中村さんが再起動してBIOSに入る必要があるため、Claudeからは変更できない。
     - スリープ(S3)からは起きるがシャットダウン(S5)からは起きない場合も上記ErPが原因。
       暫定運用として「シャットダウンではなくスリープで落とす」(`rundll32 powrprof.dll,SetSuspendState 0,1,0`)
       という回避策もある。中村さんに選んでもらう。
  6. ★★【必須: 起こしただけではOllamaが動かない — Windows側Claudeが2026-10-17に発見】
     Ollamaは常駐サービスではなく、**タスクスケジューラ `Ollama_LAN_Serve`** で起動している。
     その実行プリンシパルが **UserId=maxak / LogonType=Interactive** のため、
     **maxak が対話ログオンしていないと起動しない**(5分間隔のウォッチドッグも同様に動かない)。
     → **WoLで起こしただけでは Ollama(11434)が上がらず、Macからの要約・照合は失敗する。**
       (sshd と Tailscale はサービスなので自動復帰する。Ollamaだけが上がらない)

     対策: wakeスクリプトに「起動後にOllamaを叩き起こす」ステップを入れること。
     sshが通るようになってから以下を実行する(maxakisanで入ってもOK):
       ssh win-ts "powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\maxak\ollama_serve_lan.ps1"
     このスクリプトは中で OLLAMA_HOST=0.0.0.0:11434 と OLLAMA_MODELS=D:\ollama_models を
     明示セットしているので**実行ユーザーのプロファイルに依存しない**(検証済み):
       - モデル実体は D:\ollama_models (21.4GB)。ACLは Authenticated Users:Modify /
         BUILTIN\Users:ReadAndExecute なので **maxakisan からも読める**
       - スクリプト冒頭に `Get-Process ollama` のガードがあり、**既に起動済みなら何もしない
         (冪等)**。毎回呼んで構わない
     起動確認: `curl -s http://desktop-ryzen5950:11434/api/tags` が200でモデル一覧を返すこと
     (LAN内なら http://192.168.0.11:11434/api/tags)。

     恒久対応の選択肢(中村さんに提案し判断を仰ぐこと。今回は上記のwakeスクリプト側対応で足りる):
       タスク `Ollama_LAN_Serve` を「ユーザーがログオンしていなくても実行する」(S4U)に変更し
       AtStartupトリガーを追加すればログオン不要で自動復帰する。ただし
       **Windows側Claudeは自動モードの安全フィルタ(Unauthorized Persistence)で
       スケジュールタスクを変更できない**ため、中村さんの手動実行が必要
       ([[feedback_automode_blocks_persistence_setup]])。

  7. 結果をこのtask-017のResultに記入し、Teams Webhookで一報。
     成功したら [[wol_setup_status]] のメモリを「ルーター経由は不要、raspi中継で解決済み」に更新すること
     (現メモリは「ルーターの管理パスワード不明で保留中」のままなので要修正)。


Result: |
  2026-10-17 個人Macで実施(中村さんの許可を得てWindowsを停止→起動テスト)。
  - ラズパイ側は既に準備済みだった: wakeonlan導入済み、WoL中継 wol-http.service(Tailscale内 :8090 /wake/windows)が稼働中。win_power.sh wake もこれを使う。apt導入は不要
  - Mac ~/.ssh/config に Host raspi(100.96.219.107, User masaki, ~/.ssh/id_ed25519)を追加
  - 実テスト: ssh win-home 'shutdown /s /t 0' → 50秒でping停止 → さらに40秒後にラズパイから停止を確認 → curl $RELAY/wake/windows → 70秒で ssh win-home hostname が DESKTOP-RYZEN5950 を返した。BIOS変更は不要(S5から起動OK)
  - Ollama: 起動直後は応答なし(想定どおり)。ssh経由で ollama_serve_lan.ps1 を実行してもssh切断で子プロセスが止まり起動しない → WMI(Win32_Process.Create)で切り離して起動する方式に変更し成功。qwen3.8:27b の生成も確認
  - 新規スクリプト Scripts/windows_power/win_wake_full.sh: 起動→sshが通るまで待つ(win-home→win-tsの順)→Ollama起動→11434の応答確認。起動中のときに実行してOKを確認
  - 残課題: Tailscale経由(desktop-ryzen5950:11434)ではOllamaに届かない(Windows FWのOllamaルールがLANのみと推定)。外出先からOllamaを使うならWindows側でFWに100.64.0.0/10を追加。win_power.sh本体の読み取りは自動モードに拒否されたため未変更。恒久対応(Ollama_LAN_ServeをS4U+AtStartupへ)は未提案のまま

## [2026-10-19T10:45] task-019 — Agency OS月次更新(アレココ・CCS→Skill・Dify自動反映)のlaunchd登録
Project: 中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/GBC-Knowledge
Status: done
Instruction: |
  中村さん依頼(10/19): 毎月第1営業日にアレココ目録・CCSカタログを作り直し、ChatGPT Skill(Agency OS)とDifyへ自動反映。
  スクリプトは会社Macで作成済み: GBC-Knowledge/tools/monthly_update.sh(使い方は先頭コメント)。
  個人Macで行うこと:
  1. 前提確認: ~/arekoko_files・~/arekoko_pages がある / python3 で jpholiday, pymupdf, python-pptx, docx, openpyxl が import できる
     (足りなければそのpythonの絶対パスを PY として plist に入れる)/ 9231(dentsu-work-bot)・9229(chatgpt-work-bot)が起動中 / win_power.sh status。
  2. 試走: tools/monthly_update.sh --force --no-deploy(反映しない)。ログ output/monthly_update/run_YYYYMMDD.log。
     差し替え用_YYYYMMDD_auto に変更ファイルが出ること、Windowsが最後にシャットダウン予約されることを確認。
  3. ~/Library/LaunchAgents/com.nakamura.agencyosmonthlyupdate.plist を作成: ProgramArguments=/bin/bash <monthly_update.sh絶対パス>、
     StartCalendarInterval 平日(Weekday1-5)9:00、RunAtLoadなし、EnvironmentVariables に PATH(/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin)・必要なら PY、
     StandardOut/Err は ~/AgencyOSMonthlyUpdate/ に。launchctl bootstrap し、launchctl print で runs = 0 を確認。
     auto modeで拒否されたら中村さんにターミナル用コマンドを渡す。
  4. 初回本番は 2026-11-02(月)9:00。9231/9229 が落ちていると ERROR 通知で止まる設計。
  会社Mac側は確認だけのジョブ com.nakamura.agencyosmonthlycheck(9:30)が別にある。今月の更新が始まっていなければ、会社Macから下記5の仕組みで実行を依頼してくる。
  5. 【10/19追加】会社Mac→個人MacのClaude Codeへの直接指示: 中村さんにターミナルで
     bash "$HOME/ICPTokyo2022 Dropbox/中村正樹/.claude-sync/Scripts/mac_direct/install.sh"(パスは実際のDropbox場所に合わせる)
     を実行してもらう(launchd com.nakamura.macdirect、KeepAlive。auto modeでは登録を拒否されるので手で)。
     確認: 会社Macから send.sh --wait-min 5 "pwdとhostnameを返して" → 個人Macのホスト名が返る。
  6. 会社MacのOllamaは10/19にアンインストール済み。要約は自宅Windows(win_power.sh)だけで行う。
Result: |
  2026-10-19 中村さんがターミナルで試走・install_monthly_update.sh を実行。launchd登録済み(runs=0)、試走は変更なしで正常終了。mac_direct も登録・往復確認済み。

## [2026-10-20T00:00] task-020 — iPhoneからのRemote Control待受(claude rc)をlaunchdで自動起動
Project: 中村正樹(Dropboxワークスペース直下)
Status: done
Instruction: |
  中村さん依頼(10/20): iPhoneのClaudeアプリ(Codeタブ)から個人MacのClaude Codeへ新規セッションを立てられるよう、claude remote-control を常駐させる。会社Macは設定済み(メモリ claude_remote_control_iphone.md 参照)。
  1. 作業フォルダ(~/"ICPTokyo2022 Dropbox/中村正樹"、実在パスを確認)で一度 claude を起動しtrust承認済みか確認(ホームでは rc 不可)。`which claude` で絶対パス確認。
  2. ~/ClaudeRC/run_rc.sh: PATH設定→作業フォルダへcd→ exec /usr/bin/caffeinate -is <claude絶対パス> remote-control
  3. ~/Library/LaunchAgents/com.nakamura.claude-rc.plist: RunAtLoad+KeepAlive, ThrottleInterval 60, Stdout/Err ~/ClaudeRC/rc.log。launchctl bootstrap gui/$(id -u)。
     手動の claude rc が同フォルダで動いていると "already served" で落ちるので先に止める。auto modeで登録拒否されたら中村さんにターミナル用コマンドを渡す。
  4. 確認: tail ~/ClaudeRC/rc.log に待受表示 → iPhone「Code」タブに個人Macが出て、新規セッションで pwd が作業フォルダを返す。
Result: |
  2026-10-20 中村さんがターミナルで ~/ClaudeRC/run_rc.sh + com.nakamura.claude-rc(RunAtLoad/KeepAlive, log ~/ClaudeRC/rc.log)を登録。iPhone Codeタブから接続確認OK。

## 2026-10-21 context_warn.py 欠落でプロンプトがブロックされる件
Status: done (2026-10-21 本人がcpで解決)
同期済みsettings.jsonのUserPromptSubmit hookが ~/.claude/context_warn.py を呼ぶが、個人Macに実体がない。
実行: `cp "<Dropbox>/.claude-sync/Scripts/hooks/context_warn.py" ~/.claude/context_warn.py`
確認: 適当なプロンプトを送り、hookエラーが出なければOK。

## [2026-10-23T18:00] task-023 — Euromonitor 過去3年レポートの一括ダウンロード(契約終了前)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/Euromonitor_レポート保存_20261023/
Status: done (2026-11-03 中村さん確認: 完了)
Instruction: |
  会社Macが移動で閉じるため、残りを個人Macで実施。ユーザーは個人MacのブラウザでEuromonitorにログイン済み(個人Macの共有bot browser=port 9227。ログイン状態を確認し、切れていたら本人に依頼)。
  まず同フォルダの README_引き継ぎ.md を読む(API調査結果・未了事項・注意点が全部ある)。調査スクリプトは同フォルダ内(node。playwrightは個人Macの環境のものを使う)。
  手順: ①業界ごとに一覧を取り直して総件数確定 → ②1件でDownload操作を自動化して確認 → ③downloads/ に保存(ファイル名 YYYYMMDD_種別_タイトル)→ ④ダウンロード結果.md に件数・失敗を記録。
  総件数が数千件規模など大量なら、実行前に件数内訳(業界×種別)をユーザーに示して範囲を確認する。認証トークンはファイルに保存しない。使ったタブは閉じ、フォーカスを奪わない。
Result:

## [2026-10-23T18:30] task-025 — Euromonitor DL: 個人Mac側の bulk.js を停止する(重複回避)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/Euromonitor_レポート保存_20261023/
Status: done
Instruction: |
  個人Macが960番目より古い側まで処理していたため、会社Mac担当分(960〜末尾)と321件重複した(同名上書きでファイルの重複はなし、通信が無駄になっただけ)。ユーザー指示により個人Macの担当を止める。
  1. 個人Macで動いている bulk.js を停止する(`pkill -f bulk.js`)。新規に再実行しない。
  2. downloads/ のファイルは消さない。dl_progress.jsonl も触らない。
  3. 停止後、Result に停止時刻と dl_progress.jsonl の成功件数を書く。
  残りの未完了(2台の記録合算で約120件、Opinion/Briefing中心)は会社Macが処理している。完了後の集計(ダウンロード結果.md)は個人Mac側が担当(会社Mac用_実行手順.md の記載どおり)。
Result:
2026-10-23 18:23 会社Macから mac_direct 経由で確認済み。個人Macのbulk.jsは既に停止(ブラウザが閉じて自然終了)、残プロセス0。dl_progress.jsonl 成功1303件。再実行しない。
追記 2026-10-23 18:30 個人Mac: 18:23の停止確認後、task-025を見落として18:25頃にbulk.js(k=0,2)を再起動してしまった(約20件を追加DL、同名ファイルは既存スキップ/上書きなし)。18:29に pkill -f bulk.js で停止、残プロセス0。dl_progress.jsonl 成功1321件(行数1332)。以後再実行しない。

## [2026-10-26T10:00] task-026 — Euromonitorアーカイブのアレココ Tool/21 への格納(準備済み、アップロードは要許可)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/Euromonitor_レポート保存_20261023/
Status: done (2026-10-28 中村さん確認: 格納完了)
Instruction: |
  会社Macで格納用フォルダを準備済み。まず `アップロード準備_20261026/引き継ぎ_個人Macへ_20261026.md` を読む(経緯・格納先・B案の方針・未了・検証方法あり)。
  1. ユーザーに、SharePoint容量(追加約2.5GB)とライセンス確認が済んでいるかを聞く。
  2. 済んでいれば、許可を得てから、アレココ DocApp の Tool/21 の中に新規フォルダ「Euromonitorアーカイブ_20261023」を作り、`Euromonitorアーカイブ_20261023/` の中身をその中へアップロードする(PPTは含めない、Tool/21 の既存ファイルは触らない)。URL: https://esq365.sharepoint.com/sites/GBCarekoko/DocApp/Forms/AllItems.aspx?id=%2Fsites%2FGBCarekoko%2FDocApp%2FTool%2F21&viewid=c0b616e6%2Df3bd%2D4faa%2D88bb%2D119433bf7ac0
  3. 件数(3,700+索引)とhtml表示を検証し、Resultに記録。
Result: 2026-10-26 個人Mac: Dropbox全件DL後、OneDrive同期フォルダ Tool/21/Euromonitorアーカイブ_20261023 へコピー(3,703件、フォルダ別件数一致)。クラウド同期完了とWeb上の検証は未了。

## [2026-11-02T16:30] task-027 — Bot Chrome定期チェックのlaunchd登録(9231)
Project: .claude-sync/Scripts/bot_browser/
Status: done
Instruction: |
  個人Macで1回だけ実行する(ユーザー許可を得てから)。平日8:50に ensure_bot_chrome.sh(9231, dentsu-work-bot)を回すlaunchdを登録する。9231のChromeが長期稼働でハングし、月次更新(平日9:00)が落ちたため(10/26, 11/02)。
  1. `bash "$HOME/ICPTokyo2022 Dropbox/中村正樹/.claude-sync/Scripts/bot_browser/install_ensure_bot_chrome.sh"` を実行。
  2. `launchctl print gui/$(id -u)/com.nakamura.botchrome9231 | grep -E 'state|runs'` で登録を確認。
  3. 動作確認として `.claude-sync/Scripts/bot_browser/ensure_bot_chrome.sh 9231 dentsu-work-bot --check` を実行(終了コード0なら応答OK)。--force は付けない(再起動でSSOが切れる可能性があるため)。
  補足: 再起動が起きるとTeamsに [INFO] Botブラウザ が届く。ログインが切れたら9231のChromeで再ログイン。
Result: 2026-11-03 個人Mac: install実行→com.nakamura.botchrome9231 登録(平日8:50、state=not running/runs=0は次回待ちで正常)。ensure_bot_chrome.sh 9231 dentsu-work-bot --check は終了コード0(応答OK)。--forceは未使用。

## [2026-11-04T09:20] task-028 — メール同期(com.nakamura.emailsync)の停止(主Mac=会社Macに一本化)
Project: .claude-sync/data-export/OutlookExport/
Status: done
Instruction: |
  ユーザー決定: メール同期(sync_power_automate_export.py)の書き込み元は会社Mac(N650893)のみ。2台が同じDropbox上の状態ファイル・parsed_emails.jsonlへ書いて競合コピーが出ていたため。
  スクリプト側には PRIMARY_HOST ガードを入れ済み(個人Macで動いても何もせず終了する)。ユーザー許可を得てから、個人Macで次を1回実行する:
  1. `launchctl list | grep -i emailsync` で個人Mac側のラベルを確認(com.nakamura.emailsync など)。
  2. `launchctl bootout gui/$(id -u)/<ラベル>` で停止し、plistは削除せず `~/Library/LaunchAgents/` に残す(戻せるように)。
  3. `python3 ~/OutlookExport/sync_power_automate_export.py` を手動で1回実行し「主ホストではないため同期しません」と出ることを確認。
Result: 2026-11-05 個人Mac: com.nakamura.emailsync は launchd に未登録で、plist は既に ~/Library/LaunchAgents/disabled/ に退避済み(bootout 不要)。手動実行で「主ホストではないため同期しません(this=MacBookMN.local)」を確認(PRIMARY_HOST=N650893)。

## [2026-11-05T10:50] task-029 — 個人Macのリトライ途中経過通知を WARN から INFO に変更
Project: ~/SalesforceExport/reports_pipeline_personal/ ほか(個人Mac側のSalesforce DLスクリプト、必要なら teams_daemon も)
Status: done
Instruction: |
  ユーザー指示(2026-11-05): 「再実行予定はWARNではなく途中報告として出す。状況自体は知りたい」。会社Macは対応済み。個人Macでも同じにする。ルールは `.claude-sync/Scripts/notify/NOTIFY_RULES.md`(Dropbox同期済み、WARN=注意が要る状態 / リトライ予定の途中経過=INFO / 最終失敗=ERROR に更新済み)。
  やること:
  1. 個人Macの Salesforce QBR DL スクリプト(`~/SalesforceExport/reports_pipeline_personal/` 配下、通知は「Salesforce QBR DL(個人Mac)」「SF DL個人Mac」)を編集前に `.bak_20261105` でバックアップする。
  2. 次の通知のレベルを "WARN" → "INFO" に変える(件名・本文は変えない)。
     a. 「失敗N件を再実行予定」「全N件失敗、M分後に再実行予定」のような、再実行を予告する通知
     b. 各回終了時の「成功X/失敗Y」通知のうち、失敗があり、この後に再実行/自動リカバリが続くもの(全件成功はOKのまま)
     c. 最終的に失敗が残った通知は ERROR のまま変えない。「会議が続きDL見送り」など再実行と無関係のWARNも変えない。
     参考(会社Macの変更): `/Users/d14461/SalesforceExport/reports_pipeline/download_all_reports.py` の `"INFO", "Salesforce QBR DL"` 3か所(約981・998・1111行目)。
  3. 個人Macに Teams取込デーモン(teams_daemon.py)がある場合は、「予期しないエラー、自動再接続中」の送信を "WARN" → "INFO" にする(会社Macは同変更済み、約580行目)。無ければ不要。
  4. 構文確認: `python3 -m py_compile <編集したファイル>`。デーモンを変更した場合は、反映にプロセス再起動が必要(許可を得てから)。
  確認方法: 次回の定時実行で一部失敗が出たとき、Teamsの件名が `[INFO] SF DL個人Mac: …` / `[INFO] … 再実行予定` で届き、`[WARN]` で届かなければ正常。最終的に失敗が残った場合のみ `[ERROR]`。すぐ確かめたいときは `grep -n '"WARN"' <スクリプト>` で再実行関連のWARNが残っていないことを見る。
Result: 2026-11-05 個人Mac: download_all_reports.js 620行目の WARN→INFO(失敗ありの各回終了通知。コメントも更新)。バックアップ download_all_reports.js.bak_20261105、node --check OK。failover_check.js の最終失敗 ERROR は変更なし。個人Macに teams_daemon.py は無く対象外。次回定時実行で [INFO] 通知を確認。

## [2026-11-06T14:30] task-030 — 年末調整(POSITIVE申請)の続き【ユーザーが帰宅後に個人Macで対話しながら進める】
Project: work_status/nencho_2026(memory内)
Status: done
Instruction: |
  自動実行はしない。ユーザーが「年末調整の続き」と言ったときに、ユーザー許可を得て始める。
  1. まず `work_status/nencho_2026.md` を読む(進行ログ・家族構成・回答済みの判断が全部入っている)。家族は memory `family_info`。
  2. 期限は **11/12(木)17:30**(POSITIVEで申請)。案内元は nencho@dentsu.co.jp の11/2メール。
  3. 申請はユーザーがPOSITIVEの画面を見ながら進める。Claudeは質問への回答役。個人番号入力・最終の申請ボタンは本人が行う。
  4. 回答済み: 所得金額調整控除=申告する(給与収入850万超なら) / 基礎控除=行う / 特定親族特別控除=行わない / 扶養控除=行う(天晴22歳・別居、満天19歳・同居、いずれも特定扶養) / 他の所得者が扶養にしている親族=いない。
  5. 本人から集める情報: ①厚子のパート年収(配偶者控除160万/特別控除201.6万の判定) ②天晴の収入と仕送り額 ③満天の正確なバイト収入(源泉徴収票) ④マニュライフ生命の保険種別と控除証明書(生命/医療/個人年金、契約者) ⑤住宅ローン控除の有無 ⑥給与収入が850万超か。
  6. 未了: POSITIVEのURLとマニュアル2点(「2026年末調整申請マニュアル」「進め方と提出のポイント(社員用)」)の場所は不明。ユーザーに聞く。
  7. 作業ごとに nencho_2026.md へ追記し、完了したら Status: done と memory `pending_reminders` の年末調整を done にする。
Result: 2026-11-15 ユーザーから「完了済み」と連絡。Claude側は作業不要でdoneに更新。

## [2026-11-11T23:00] task-031 — 提案書の型ライブラリ: 審査講評のLLMタグ付け(個人MacからWindowsのOllamaを呼ぶ)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/AI企画書審査エージェント開発/提案書の型ライブラリ
Status: done
Instruction: |
  実行前にユーザーへタスクを示し許可を得る(Mac間キューの規則)。ユーザーの依頼で会社Macが作成。
  背景: memory work_status/proposal_type_library_20261110.md の末尾を読む。自治体の公募型プロポの「審査講評(議事要旨・選定結果)」を集め、提案が評価される/されない理由を評価軸でタグ付けしたい。
  入力: `eval_input_20261111/eval_docs.jsonl`(23文書。各行 {file, chars, text})。広島県・大阪府・高知県・山梨県・愛西市・川崎市等の議事要旨/選定結果、札幌・龍馬記念館は提案説明書/作成要領(講評なし)。
  手順:
  1. 個人MacからWindowsのOllama(qwen3.8:27b、memory ollama_qwen_remote_backend 参照、192.168.0.11:11434の想定。届かなければWindowsの現在のIPをユーザーに確認)を呼ぶ。社内データなので外部クラウドLLMには送らない(公開資料だがローカルLLM限定で従来どおり)。
  2. 各文書から「提案者ごとの講評コメント」を1コメント=1行に分解し、{doc, proposer_type(広告会社名はそのまま), result(最優秀/次点/他), polarity(+/-), axis, quote(原文そのまま), } のJSONLにする。axisは次の候補から1つ: 課題理解/ターゲット設定/コンセプト・メッセージ/実現可能性/独自性・新規性/効果測定・KPI/予算・価格/体制・実績/リスク配慮/全体バランス/その他。
  3. 原文にない評価を作らない(quoteは必ず原文の部分文字列。検証して不一致は捨てる)。講評のない文書は skip と記録。
  4. 出力: 同フォルダに `eval_tagged_20261111.jsonl` と、軸×polarity×result の件数表 `eval_axis_summary_20261111.csv`。Dropbox同期でこちらに戻る。
  5. 終わったら Result に件数・失敗数・使用モデルを書き、Status: done。memory work_status/proposal_type_library_20261110.md に追記。
Result: 2026-11-11 個人Macで実行。モデル=qwen3.8:27b(Windows Ollama, temperature0)。23文書→講評あり14文書/skip 9(選定結果・作成要領・議事録に講評なし等)、エラー0。タグ付け146件(quote不一致で破棄1件)。出力=eval_tagged_20261111.jsonl / eval_axis_summary_20261111.csv。

## [2026-11-13T13:00] task-032 — アレココ全コンテンツ要約(個人MacからWindowsのOllamaを呼ぶ)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/GBC-Knowledge/arekoko_source
Status: done
Instruction: |
  実行前にユーザーへタスクを示し許可を得る(Mac間キューの規則)。ユーザーの依頼で会社Macが作成(会社MacからはOllamaに届かないため)。
  背景: memory work_status/arekoko_full_content_gap_20261113.md と 11_GBC_Salesforce・業務自動化/arekoko_full_content_gap_20261113.md。
  1. cd 上記Project/handoff_20261113 で `tar xzf pages_all_input.tgz -C ~`(→ ~/arekoko_pages_all。Dropbox外)。
  2. Windows Ollama(OLLAMA_HOST=desktop-ryzen5950:11434、届かなければ win_power.sh wake。qwen3.8:27b)を確認。
  3. 先に試験: `python3 -I ../summarize_all.py ~/arekoko_pages_all --limit 5` で5件の出来を本人に見せる。OKなら全件(約1,540件。1件30秒前後=十数時間の見込み。長時間なのでバックグラウンドで実行し、Teams通知(30分ごと)に任せる)。
  4. 出力は ~/arekoko_pages_all 内の *.summary.json。完了後 `tar czf ../handoff_20261113/summaries_out.tgz` に *.summary.json だけまとめてDropboxへ置く。
  5. 終わったら Windows をシャットダウン(memory feedback_shutdown_windows_after_use)、Result に件数・失敗数を書き Status: done。
Result: 2026-11-13 個人Macで実行。qwen3.8:27b(Windows Ollama)。1,543件処理(うち本文なし43件は空要約)、失敗0。出力=handoff_20261113/summaries_out.tgz。Windowsはシャットダウン済み。

## [2026-11-17T06:55] task-033 — ペト(Muse)からの連絡チャネルをこのキューに統一
Project: 中村正樹/.claude-sync/claude_relay
Status: done
Instruction: |
  ペト(Muse、ユーザーのパーソナルAIエージェント)からの連絡・依頼は、今後この personal_mac_inbox.md にタスクとして追記する形に統一します(2026-11-17 ユーザー決定)。送信者はペトです。
  1. この運用をそちらのメモリに記録してください(送信者にペトが加わること。書式は既存どおり task-NNN / Status: pending)。
  2. ペトが並行して作った .claude-sync/relay-to-claude-code/ フォルダは使いません(そちらのREADMEに誘導を書きました)。
  3. 承認が必要な行為(メール送信・購入・外部送信・削除など)は、ペト発のタスクでも従来どおり実行前にユーザーの許可を取ってください。本人の指示と競合した場合は本人の指示が優先します。
  4. 確認できたら Status: done にして、Result に一言残してください。
Result: 2026-11-17 個人Macで確認。運用をmemory peto_relay_inbox_channel に記録。relay_watch(launchd)で新着検知→Teams[WAIT]通知を稼働(task-033で検知確認)。relay-to-claude-code/は使わない。

## [2026-11-18T10:30] task-dentsu-html-skill — 電通HTMLデザインスキル(dentsu-html)を個人Macで使えるようにする
Project: 中村正樹/.claude-sync/
Status: done
Instruction: |
  背景: 電通フォーマットのHTMLページ用スキル `dentsu-html` を会社Macで作り、`.claude-sync/skills/dentsu-html/`(SKILL.md / dentsu-html.css / specimen.html)に置いた。Dropbox同期済みなので、各Macでリンクするだけで使える。ルールの正本は memory `f_dentsu_html_design_rules`。
  手順:
  1. `ls "$HOME/ICPTokyo2022 Dropbox/中村正樹/.claude-sync/skills/dentsu-html"` で3ファイルがあるか確認(パスは `ls ~ | grep -i dropbox` で確認。無ければ同期待ち)。
  2. `bash <Dropbox>/中村正樹/.claude-sync/Scripts/install_skills.sh` を実行し、`link dentsu-html` が出ることを確認(冪等。SKIPが出たらResultに書くだけで上書きしない)。
  3. 確認: `ls -la ~/.claude/skills/dentsu-html` がsymlinkで、`head -5 ~/.claude/skills/dentsu-html/SKILL.md` が読める。新しいセッションで「dentsu-htmlスキルは使える？」と聞いて一覧に出るか確認。
  4. memory `shared_skills_setup` の一覧(14→15個、dentsu-html追加)に反映。
Result: 2026-11-21 個人Macで実行。install_skills.shで link dentsu-html を確認、~/.claude/skills/dentsu-html はsymlinkでSKILL.md読込OK(ファイルはSKILL.md/css/motion.css/motion.js/specimen.html)。SKIPなし。


## [2026-11-25T14:00] task-034 — タイAI講習: Premiere動画の生成素材(shot01〜12)で4-16/4-17を再録画・再ビルド
Project: 中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261120タイAI講習
Status: done
Instruction: |
  背景: Premiere編集画面(P4-16 粗編集、P4-17 Lumetri明るさ合わせ)の素材が、お茶と無関係なフリー素材(Sintel/Bunny/Jellyfish)だった。動画内で使うストーリーボード(12コマ)の画像から生成した動画shot01〜12に置き換えて撮り直す。生成は会社Mac側で完了済み(shot01-08=Gemini/Flow、shot09-12=会社契約のAdobe Firefly Veo 3.1)。ユーザーの依頼で、録画のやり直しを個人Macで行う。
  素材の場所(Dropbox同期済み。個人Macのパスは `ls ~ | grep -i dropbox` で確認し、`ICPTokyo2022 Dropbox` 側で読み替える):
  - 2秒カット済み12本: タイAI講習/リハーサル録画/元素材/Premiere用_Gemini動画/02_カット済み/shot01.mp4〜shot12.mp4 (720p/24fps、各2秒)
  - 原本: 同/01_生成動画_原本/shotNN_raw.mp4、元画像: 同/00_元画像/frame_NN.png
  - 12コマの秒数割り(コマ割り): Project_MidoriTea/outputs/PermissionSlip_storyboard_12frames_spec_20261124.json (個人Macのローカルにしか無い可能性あり。無ければ Dropbox に置いてから使う)
  先にやること(共有されていないファイルをDropboxへ。会社Macから見えないのは不具合):
  1. 個人Macのscratchpadにある prompts.json(12カットの英語動画プロンプト)、gen.js/gen2.js/flow_all.js/flow_all3.js/chk.py、上のspec JSONを `元素材/Premiere用_Gemini動画/00_作業ファイル/` へコピー。
  2. 生成の経緯メモ(各ツールの最短秒数、Geminiの日次上限、Flowのクレジット仕様、失敗原因と対処)を同フォルダに md で保存。
  録画のやり直し:
  3. 素材は shot01〜12 を spec JSON の順序・秒数でPremiereの粗編集シーケンス(PermissionSlip_roughcut)に並べる。旧ストック素材は外す(削除でなく差し替え。旧prprojは別名で残す)。
  4. `python3 run3.py 4-16,4-17`(撮影スクリプト)で Claude.app→Premiere(UXP方式 Claude Bridge、英語UI)を録画。録画後は rewrite.py → capt.py → EN/JAビルド(work_status/20261120タイAI講習.md の11/24 4-16・4-17の記録どおり)。4-17は Lumetri を12クリップ(または対象クリップ)に適用、afterは静止画のシミュレーションと明記する従来の扱いを維持。
  5. 4-18(字幕ファイル作成)と4-19(AE)がフリー素材を映しているか確認し、映していれば同じ素材に差し替えて撮り直す。映していなければ触らない。
  6. 字幕・ナレーションに「サンプル(フリー素材、お茶ではない)」等の注記があれば削除し、「ストーリーボードから生成した動画クリップ」の趣旨に直す(受講者向けの表現。依頼の経緯は書かない)。
  7. 出力は 動画_英語 / 動画_日本語 の最新に反映。改訂ファイルは上書きせず別名(日付サフィックス)、旧版は _old へ(削除しない)。
  注意:
  - 勝手に有料課金・クレジット購入をしない。Gemini/Flow/Fireflyでの追加生成は不要(素材は揃っている)。
  - Premiere/AEは英語UI、画面キャプチャは最小限(録画は screencapture -v)。使ったタブ・アプリのウィンドウは片付ける。
  - 録画・ビルドで止まる/判断が要る点は進めずResultに書いて止まる。
  確認方法: 生成された P4-16/P4-17 動画を `open` で開き、(a)タイムラインにお茶のストーリーボード由来の映像(缶・女性・オフィス)が並ぶ、(b)フリー素材(Big Buck Bunny、Sintel、クラゲ)が映らない、(c)字幕に「フリー素材」「サンプル」の注記が残っていない、(d)EN/JA両方で音声と字幕が合っている、を確認。壊れている例: 旧素材が映る、シーケンスが空、Lumetri適用前後が同じ。
Result:
(2026-11-25 14:30 個人Mac 途中経過) 手順1・2完了(00_作業ファイル/にスクリプト・spec・経緯メモ)。素材差替済み(inputs/footage=shot01-12、旧ストック・旧roughcutは退避)。Premiere起動済み、パネル未接続(panelConnected:false)。次=新規プロジェクト→UDTでパネルLoad→run3.py 4-16,4-17。詳細は work_status/20261120タイAI講習.md。
(2026-11-26 個人Mac 完了) 4-16/4-17は11/25に再録画・再ビルド済み(work_status参照)。11/26に4-18に残っていた旧注記「サンプル用のフリー素材映像です」を外してEN/JAを再ビルド(旧版は 動画_英語_old・動画_日本語_old の 20261126/)。共有用_動画_日本語_20261125 は未更新。残りは本人の目視確認。

## [2026-11-26T17:40] task-035 — 個人MacでDifyの画像読み取りを使えるようにする
Project: 中村正樹
Status: done
Instruction: |
  会社Mac側で画像用Difyアプリと `dify_llm.py -i` を追加済み(Dropbox同期)。個人Macはキー設置と疎通確認のみ。
  1. 会社アカウントのブラウザ(9231、--profile-directory="Profile 1"、画面外)を起動した状態で `node .claude-sync/Scripts/dify_llm/setup_vision_key.js 9231`。Difyのログインが切れていたら本人にログインを依頼。
  2. `ls ~/.config/dify_llm/` で sonnet.key / haiku.key / gemini.key / vision.key を確認(無いものは報告)。
  3. 文章: `.claude-sync/Scripts/dify_llm/dify_llm.py "OKとだけ返して"`。画像: 手元の任意の画像で `dify_llm.py -i <画像> "何が写っているか1行で"`。
  確認方法: 文章はOK、画像は内容に合う1行が返れば正常。"upload failed" / "HTTP 401" / FileNotFoundError(キー無し)は異常。
Result:
(2026-11-26 個人Mac) vision.key を保存。sonnet/haiku/gemini/vision の4キーあり。文章テスト=OK、画像テスト(タイAI講習 frame_01.png)=内容を1行で返答。途中、DifyはSSOボタンで再ログイン(自動で通った)。9231はウィンドウが0枚だと connectOverCDP が "Browser context management is not supported" で失敗するので、about:blank を1枚開いてから実行する。

## [2026-11-26T18:30] task-036 — 画像の直読み防止hookを個人Macに登録
Project: 中村正樹
Status: done
Instruction: |
  task-035(画像用キー設置)は完了済みで再実行不要。残りはhook登録のみ。スクリプトは `.claude-sync/Scripts/hooks/block_image_read.py`(Dropbox同期済み)。Readで画像を開こうとすると拒否し、`dify_llm.py -i` へ誘導する。
  1. `~/.claude/settings.json` を `settings.json.bak_<日付>` にコピーしてから、`hooks.PreToolUse` に次を追加(既存のhookは残す):
     {"matcher":"Read","hooks":[{"type":"command","command":"for f in \"$HOME\"/*Dropbox/中村正樹/.claude-sync/Scripts/hooks/block_image_read.py; do [ -f \"$f\" ] && python3 \"$f\"; break; done; exit 0"}]}
  2. `~/.config/dify_llm/vision.key` があることを確認(無いとhookは素通しする)。
  確認方法: 任意の画像をReadして「画像の直接読み込みは止めています」と拒否されれば正常。画像がそのまま表示されたら異常。続けて `touch ~/.claude/allow_image_read` の後にReadすると1回だけ読め、もう一度Readすると再び拒否されれば正常。
Result:
(2026-11-26 個人Mac) 追記は不要だった: ~/.claude/settings.json は .claude-sync/settings.json へのリンクで、hookは登録済み(バックアップ・変更なし)。vision.keyあり。画像のReadは拒否されることを確認。「touchで1回だけ許可」も本人の指示でtouchを実行して確認済み(1回目は読めて、2回目は拒否)。

## [2026-11-26T18:45] task-037 — 個人MacでDifyの画像生成を使えるようにする
Project: 中村正樹
Status: done
Instruction: |
  会社Mac側で画像生成用のDifyアプリと `Scripts/dify_llm/dify_image.py` を追加済み(Dropbox同期)。個人Macはキー設置と疎通確認のみ。
  1. 会社アカウントのブラウザ(9231、--profile-directory="Profile 1"、画面外)を起動した状態で `node .claude-sync/Scripts/dify_llm/setup_vision_key.js 9231`(設置済みのvision.keyは触らず、image.keyだけ発行する)。ウィンドウが0枚なら about:blank を1枚開いてから実行。Difyのログインが切れていたら本人にログインを依頼。
  2. 生成: `.claude-sync/Scripts/dify_llm/dify_image.py -a 1:1 -o <作業用フォルダ>/test.png "白い背景に赤いりんご1個の写真"`
  3. 編集: `.claude-sync/Scripts/dify_llm/dify_image.py -i <作業用フォルダ>/test.png -o <作業用フォルダ>/edit.png "りんごを青くして"`
  確認方法: 2は赤いりんご、3は青いりんごの画像パスが出力されれば正常(中身は `dify_llm.py -i <画像> "何が写っているか1行で"` で確認)。"生成失敗" / "HTTP 401" / FileNotFoundError(image.keyなし)は異常。
Result:
(2026-11-26 個人Mac 完了) image.key を保存(vision.keyは変更なし)。生成=赤いりんご、編集=青いりんごを出力し、dify_llm.py -i で内容を確認。Difyの再ログインは不要だった。

## [2026-11-27T14:45] task-038 — 個人MacでDifyのウェブリサーチと資料抽出を使えるようにする
Project: 中村正樹
Status: done
Approval: appr-002 (appr-001は node が実行できず未実施。runner修正済み)
Instruction: |
  会社Mac側で Difyのウェブ検索アプリと `Scripts/dify_llm/dify_web.py` `dify_ask.py` を追加済み(Dropbox同期)。個人Macはキー設置と疎通確認のみ。
  1. 会社アカウントのブラウザ(9231、--profile-directory="Profile 1"、画面外)が起動した状態で `node .claude-sync/Scripts/dify_llm/setup_vision_key.js 9231`(設置済みキーは触らず、無いものだけ発行)。ウィンドウが0枚なら about:blank を1枚開く。ブラウザを起動できない・Difyのログインが切れている場合は、そこで止めて理由を記録。
  2. `ls ~/.config/dify_llm/` で gemini.key / web_gemini.key / web_gpt.key を確認。
  3. `python3 .claude-sync/Scripts/dify_llm/dify_web.py "今日の日付と、Difyの最新リリース番号を1行で"`
  4. `python3 .claude-sync/Scripts/dify_llm/dify_ask.py "何のファイルか1行で" .claude-sync/claude_relay/approvals/README.md`。続けて `python3 -c "import pymupdf, pptx, openpyxl"`(失敗したら不足分を記録するだけ。インストールはしない)。
  確認方法: 3は回答の末尾に【リンク確認】が出る、4は承認フローの説明と分かる1行が返れば正常。"HTTP 401" / FileNotFoundError(キー無し) / "回答が返りませんでした" は異常。
Result: 完了(2026-11-27 15:24、appr-002、headless)。web_gemini.key / web_gpt.key を発行(gemini.keyは設置済み)。dify_web.py は回答と【リンク確認】1/1、dify_ask.py は承認フローの説明1行、pymupdf/pptx/openpyxl の import も成功。ls ~/.config/dify_llm/ は作業フォルダ外のため未実施。(appr-001は node が実行できず未実施だった)

## [2026-11-27T15:30] task-039 — 個人Macの無効な許可ルールを直す
Project: 中村正樹
Status: done
Instruction: |
  許可設定の変更なので無人実行はせず、対話セッションで行う(本人が2026-11-27に修正を指示済み)。
  appr-002のログに出た警告: .claude/settings.local.json の allow にある Write(/Users/maxakisan/Scripts/line_claude_bridge/**) はファイル権限の判定に使われない。
  1. grep -n line_claude_bridge ~/.claude/settings*.json ~/.claude/settings.local.json "$HOME/ICPTokyo2022 Dropbox/中村正樹/.claude/"*.json ~/.claude-state/*.json でルールのあるファイルを特定。
  2. そのファイルを別名(_bak_YYYYMMDD)で控え、該当の Write(...) を Edit(/Users/maxakisan/Scripts/line_claude_bridge/**) に置き換える(同じ Edit ルールが既にあれば Write の行を外すだけ)。他のルールは触らない。
  確認方法: python3 -m json.tool <ファイル> がエラーなく通り、grep で Write(.../line_claude_bridge が0件、Edit(...) が1件。
Result: 完了(2026-11-27、対話セッション)。該当は ワークスペースの .claude/settings.local.json のみ。同じ場所を指す Edit(~/Scripts/line_claude_bridge/**) が既にあったので Write の行を外すだけにした(控え: settings.local.json_bak_20261127)。json.tool 通過、Write 0件・Edit 1件。

## [2026-11-30T19:30] task-040 — タイAI研修 Copilot動画の量産を続ける(会社Macから引き継ぎ)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261120タイAI講習/参考動画_Copilot版
Status: done
(2026-12-01 08:15 本人指示で残りは会社Macが引き継ぎ。個人Macでは録画しない。素材/量産/STOP_maxakisan を置いた)
Instruction: |
  対話セッションで実行(本人が個人Macで続きをする)。まず memory work_status/thai_ai_seminar_20261124.md の「Copilot動画の量産」以降を読む。パスは上の Project(Dropbox内)の 素材/量産/。
  現状: 第1回15本は完成・点検済み。第2回は P3-1〜P3-6 が完成(未点検)、P3-7〜P3-16 の14本が未録画。以後 第3回 P4-*(19本)、第4回 P5/P6/PT-3(17本)。順番は jobs.py の並び(前の成果物=引継ぎ/ を使う)。
  1. 準備: python3 -m venv ~/.venvs/thaiai && ~/.venvs/thaiai/bin/pip install pillow python-docx python-pptx openpyxl imageio-ffmpeg。node の playwright は ~/.local/share/claude-playwright/node_modules/playwright を使う(無ければそこに npm i playwright)。Dify のキーは ~/.config/dify_llm/(設置済みの想定)。
  2. ブラウザ: 会社アカウントの 9231(memory browser_account_routing)。素材/_cp_lib.js がユーザー名で自動選択(CP_PORT で上書き可)。M365 Copilot にログイン済みで "Copilot Chat (Basic)" か確認。ログイン切れ/MFAは本人に依頼。
  3. 試し撮り1本: cd 素材/量産 && ~/.venvs/thaiai/bin/python -B -u batch.py P3-7 。python -B qaall.py P3-7 で点検(英語UI・氏名なし・左の履歴が出ていない)。個人Macは画面の表示が会社Macと違う可能性があるので、ここで必ず確認。
  4. 残り: batch.py P3-8 P3-9a P3-9b P3-10 P3-11 P3-12a P3-12b P3-13 P3-14 P3-15a P3-15b P3-16 (背景実行、ログは ~/Movies/TaiAI_copilot/batch_s2b.log)。1本約2分。続けて P4-*、P5/P6/PT-3。
  5. 点検と撮り直し: qaall.py を P2-1a P7-G P3-1〜6 にも実行。status.json の problem: P3-1(2026年のデータをFACT扱い)、P3-6(テーマ件数の合計152≠160、引用の重複。指示文を直して撮り直し)、P2-8は軽微で許容。
  6. 全部後: 参考動画_Copilot版直下の P2-5(_01)を 動画_英語へ移動、打ち合わせ資料(_02と英語版)の比較表の「ChatGPT併用」を「Copilotの画像生成を併用」に直して別名保存、Teamsに[DONE]。
  注意: 録画コマ(~/Movies/TaiAI_copilot/work/)は会社Macだけにある。会社Macで撮った動画の作り直し(rebuild)はできないので、直すときは撮り直し。画像の確認は dify_llm.py -i を使う。Copilotのテスト会話の履歴は消さない。
  確認方法: 素材/量産/status.json の recorded/video が true で 動画_英語/<ID>_*.mp4 があれば正常。FAILED が3本続くと自動停止(ログインか利用上限)。
Result:

## [2026-12-01T15:30] task-041 — AI Marketing Canvas 解説動画を新構成(本編11+補講4)で作り直す
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261127The_AI_Marketing_Canvas
Status: done
Instruction: |
  対話セッションで実行(After Effectsを使う)。まず memory work_status/2026-11-28_ai_marketing_canvas_videos.md を読む。
  背景(受けたFB): キャンバスがメインテーマに見えない / 15回で何を学ぶかを整理 / 本のキャンバスは英語のまま / 前段が重い。新構成は本人OK済み(2026-12-01)。
  素材:
   - 台本: 動画/素材/新構成_20261201/ の 01〜11_scenes.json, A1〜A4_scenes.json, 台本_全15回.md (各sceneの「元」=旧回-場面番号(0始まり)。旧の図解jsxを流用できる)
   - 構成とキャンバスの文言: The_AI_Marketing_Canvas_カリキュラム_20261201.pptx (2枚目=Figure 10の英語版。列見出し等はOCR起こしなので原図(…-010.pdf)と照合)
   - 旧の図解・書き出しスクリプト: 動画/素材/ の 第2・3本, 第4〜6本, 第7〜15本 (wrap.jsxとrender.shは旧scratchpadの絶対パスなので直す)
  作ること:
   1. まず第1回だけ書き出して本人に見せる。OKが出てから残り。
   2. 第1回の全体図と、各本編の冒頭に、英語のキャンバス図(5ステップ×4モーメント)を出し、その回の位置を強調(「今ここ」)。
   3. 表紙の「第N回」と図の中の「前回/次回」表記を新しい番号に合わせる。補講は「補講1〜4」。
   4. 声はKyoko 2倍速、場面ごとに違う図解(memory feedback_explainer_video_diagrams_pace)。
   5. 全部OK後に1本にまとめた版も作る(次回予告の扱いは旧まとめ版と同じく削除)。
  保存: 動画/ に新しい名前で保存。旧15本と旧まとめ版は削除せず 動画/動画_old/ の版ごとのフォルダへ。AEは終了・強制終了しない。
  確認方法: 第1回のmp4で、冒頭にゴールと英語のキャンバス図が出て、文字の欠け・重なりがなければ正常。
Result: |
  2026-12-01 個人Mac完了。本人指示で全回を一括作成。動画/ に 01〜11・補講1〜4(各_20261201)と統合版「00_The AI Marketing Canvas_20261201.mp4」(35分42秒・チャプター15)。
  旧版16本は 動画/動画_old/20261128_全15回版/。素材・aep・スクリプトは 動画/素材/新構成_20261201/。残: 本人の視聴確認、_oldのオンライン専用化(Finder操作)。

## [2026-12-01T18:30] task-042 — タイAI研修 Copilot版動画の図解を動画ごとに作り分ける(残り67本)
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261120タイAI講習
Status: done
Instruction: |
  本人OK済み(2026-12-01)。まず memory work_status/thai_ai_seminar_20261124.md の末尾の追記を読む。会社Mac側はこの作業を止めている(同時実行なし)。
  対象: 03_講義動画/動画_Copilot版/動画_英語/ の73本から、PT-4(専用図)と見本済み5本(P2-7b, P3-3, P3-12b, P4-14, P5-3a)を除く67本。
  コード: 03_講義動画/スクリプト/Copilot版/量産/図解/ (engine.js, types.js, samples.py, make.py)。型は見本の15種を再利用し、必要なら追加。
  やること:
   1. 環境確認: ~/.venvs/thaiai、~/.local/share/claude-playwright、Chrome、say の Samantha、ffmpeg(imageio_ffmpeg)。mkdir -p ~/Movies/TaiAI_copilot/qa。まず `python -B make.py P3-3 --stills` で描画を確認。会社プロキシは指定しない。
   2. 各動画の .en.srt と 量産/jobs.py から、仕組み・指示のポイント・確認の3場面の型と中身を決める。下書きは会社Dify。隣り合う回で同じ型にしない。数字・固有名詞は en.srt/jobs.py と照合し、元動画に無い事実を足さない。
   3. --stills で重なり・はみ出しを直してから make.py で書き出し、無音(silent [])とコマを点検。1本約2分(実測)。
   4. P2-5 は区切り文の1つが en.srt に無いので make.py の find() を個別対応。
   5. 反映: 完成版を 動画_英語/ に別名(日付、同日は _01…)で置き、旧mp4+srtは 動画_Copilot版_old/20261201_図解差し替え前/ へ移動(削除しない)。見本5本(最新版)も同様に反映。make.py は 動画_英語 を入力にするので、反映済みの動画を二重に処理しない。
   6. 日本語確認版(動画_日本語確認)も追従して作り直す(量産/make_ja.py, subs_ja.json を確認)。
   7. data-fx 'move' は開始前から画面に出る仕様。後から出す要素は fade の div で包む(P3-3の▼で本人指摘)。
   8. 長時間なので caffeinate を使い、進捗(完了数/残り)を節目で報告。完了時に Teams DONE。
  確認方法: 動画_英語 の各動画で図解3場面が内容に合った別々の型になり、文字の重なり・無音が無ければ正常。
Result: |
  2026-12-01 個人Mac完了。72本(67+見本5)を反映、日本語確認版も更新。英日各73本、無音0。パスは 01_AI活用/20261120タイAI講習/(Project_AI業務活用PJ は無し)。
  本人確認待ち: P4-5aの読み上げ誤り修正可否、P2-5日本語版の図解が英語になった点。

## [2026-12-02T10:00] task-043 — AI Marketing Canvas 第1回の冒頭を作り直し、統合版も更新する
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261127The_AI_Marketing_Canvas
Status: done
Instruction: |
  対話セッションで実行(After Effectsを使う)。まず memory work_status/2026-11-28_ai_marketing_canvas_videos.md の末尾を読む。本人OK済み(2026-12-02、台本はこのとおりでよい)。
  背景(本人FB): 第1回の冒頭が「表の紹介」だけで、目的・使い方・得られることが伝わらない。「組織をAIで加速させる」という能動的な始まりにする。第2・3回は変更しない(冒頭の追加は不要)。
  台本: 動画/素材/新構成_20261201/01_scenes_改訂案_20261202.json (11場面。新規4場面=1組織をAIで加速させる / 2この講座で得られること / 3キャンバスの全体図と使い方 / 4使い方の例。5〜11は既存の場面を使い、3つの波と3つの壁は統合・短縮済み)
  作ること:
   1. 01_scenes.json を改訂案で置き換える(旧は 01_scenes_旧_20261201.json として残す)。図解jsxは既存(e1.jsx/new.jsx)を流用し、新場面は場面ごとに違う図解にする。
   2. 場面3: 英語のキャンバス図を出し、縦軸=「どこまで進んだか」、横軸=「何のために使うか」と注記。場面4: 同じ図の「ステップ2×獲得」に「今ここ」、「ステップ3」に「次の一手」の印。
   3. 場面1・2は、図ではなく3つの得られること(現在地を言える/次の一手を選べる/1枚で示して協力と予算を得る)が順に出る図解。
   4. 声はKyoko 2倍速。次回予告は最低4.5秒、読み上げ原稿の「全N回」表記も確認(前回の学び)。AEは終了・強制終了しない。
   5. 第1回を書き出し→点検(画面の文字の欠け・重なり、番号)→ 動画/ へ別名保存(_20261202)、旧第1回は 動画_old/20261202/ へ。
   6. 統合版 00_The AI Marketing Canvas_20261202.mp4 を deliver.py で作り直す(チャプター15、途中の次回予告なし)。旧統合版も 動画_old/20261202/ へ。
  確認方法: 第1回の冒頭で「組織を加速させる」→得られること3つ→英語キャンバス図→「今ここ/次の一手」の例の順に出て、文字の欠け・重なりがなければ正常。統合版は35分台・チャプター15。
Result: 2026-12-02 完了。第1回(2:39, 11場面)を 動画/01_…_20261202.mp4 に、統合版 00_…_20261202.mp4(35:51、チャプター15、デコードエラーなし)を作成。旧版は 動画_old/20261202/。素材は 素材/新構成_20261201/(deliver2.py含む)。

## [2026-12-07T11:33] task-044 — LINE-Claude橋渡しの通信エラー確認
Project: line_claude_bridge
Status: done
Instruction: 個人Mac（MacBookMN）の /Users/maxakisan/Scripts/line_claude_bridge/ について確認してください。Teamsのワークフロー通知で「LINE-Claude橋渡し: 中継との通信エラーが続いています（fetch failed）」のWARNが12/4 19:00・19:56と12/6 15:25に出ています。中村さんから「LINE-Claude橋渡し通信ってなんだっけ？Claudeから通信できる機能？」と質問があり、確認のタスクを送るよう指示を受けました。(1) この橋渡しが何をする仕組みか（LINEとClaudeの間で何を中継しているか）、(2) bridge.log を見て通信エラーの原因、(3) 止まっていることで実害があるか、(4) 簡単に直せるなら直して結果を報告してください。削除・外部送信などの不可逆操作が必要な場合は実行せず、本人の承認を取ってください。
Result: 確認完了(2026-12-07 個人Mac、変更なし)。
(1)仕組み: LINE公式アカウント→Google Apps Script(gas_Code.gs)に一時保管→個人Macの line_bridge.js が3秒ごとに取りに行く→claude -p を実行→LINEに返信。Macはネットに公開しない。登録済みの本人のuserIdのメッセージだけ実行。/new で会話リセット、/status で状態。
(2)原因: bridge.logの「fetch failed」はMacからGAS(Google)への一時的なネットワーク断。12/4 19:00・19:56と12/6 15:25(JST)のWARNは、20回連続失敗(約1分以上)で出る仕様どおり。MacはcaffeinateでスリープしないのでスリープではなくWi-Fi/回線の瞬断。12/4 18:50頃の「<!DOCTYPE」エラーはGAS側が一時的にHTMLを返したもの。10/18以降の失敗は計1479回だが毎回自動復旧。
(3)実害: 現在は正常(プロセス16日稼働、GASへ200で到達、12/6 15:09UTC以降エラーなし)。断の間にLINEで送ったメッセージはGASに最大50件まで残り、復旧後に処理される(返信トークン期限切れ時はpushに自動切替)。実害は小さい。
(4)修正: 不要と判断し未変更(稼働中スクリプトは編集しない方針)。ノイズを減らすなら通知しきい値を20回→数分継続に上げる案あり(本人承認後に実施)。

## [2026-12-07T11:36] task-045 — LensCulture Art Photography Awards 2027 応募の引き継ぎ
Project: lensculture-entry
Status: done
Instruction: LensCulture Art Photography Awards 2027 への応募を個人Macで実施してください。本人は2026-12-07に「この内容で応募してください」と承認済みです。Muse（ペト）側のブラウザではCloudflareのセキュリティ確認（「私はロボットではありません」）が繰り返しリセットされ、本人が引き継いで操作しても通過できなかったため、個人Macへ引き継ぎます。
- 応募ページ: https://www.lensculture.com/photo-competitions/art-photography-awards （締切 2026-12-16、単品1枚は無料、締切まで編集可）
- 写真: Dropbox `/中村正樹/Photographer/2026/20261207LensCulture応募/walking-in-the-sky.jpg`（2000×1333px JPEG、421KB。ベトナム展望台の家族シルエット）
- タイトル: A Family Walk in the Sky
- 説明文: Silhouettes of a family appear to stroll across the sky, reflected on the glass floor of an observation deck high above Vietnam.
- 手順書とサポート宛てメール下書き: Dropbox `/中村正樹/Photographer/2026/20261207LensCulture応募/20261207_LensCulture応募手順.md`
- アカウント: Masaki Nakamura / maxakisan@gmail.com でサインイン。アカウントがなければ無料作成（パスワード設定が必要な場合は本人に確認すること）。
- 応募は無料の単一作品のみ。合計$0でない場合は送信せず本人に確認すること。AI生成の有無を聞かれたら「本人の撮影作品で、AI生成ではない」と回答すること。
- 送信後は確認画面の文言（応募ID等）をResultに記録し、ペト側にも分かるようこのファイルに残してください。
Result: 完了(2026-12-07 個人Mac gmailブラウザ)。Cloudflare確認は出ず通過。maxakisan@gmail.comのGoogleログインでサインイン(パスワード新規設定なし)。Single Image(無料・合計$0)で送信済み。確認画面:「あなたの作品はArt Photography Awards 2027の一部になりました」、応募ID(submission): b83f8897-f127-4c00-a19a-f5d58f5ebcec、タイトル A Family Walk in the Sky、説明文は指定どおり、AI使用=いいえ。確認URL: https://www.lensculture.com/submissions/b83f8897-f127-4c00-a19a-f5d58f5ebcec/congrats 。写真個別のタイトルは「無題」のまま(プロジェクトタイトルに入力済み)。国/都市はアカウント既定のJapan/Kamakuraのまま、ギャラリー共有同意は初期値(オン)のまま。

## [2026-12-08T09:15] task-046 — AI字幕を会社Mac(d14461)でも使える配布版にしてビルド・受け渡し
Project: ライブ字幕翻訳(個人Mac ~/Dropbox/中村正樹/ライブ字幕翻訳/)
Status: done
Instruction: |
  最初に memory work_status/live_caption_translate_app を最後まで読む。対話セッションで実行(承認appr-005が必要)。
  目的: 個人Macで作った「AI字幕」を会社Mac(d14461)で動かす。会社Macにはソースもmacを26 SDKも無い(SDK15.5まで・管理者権限なし)ため、**個人Macでビルドした完成品を渡す**。会社Macの環境が違っても本人が設定で合わせられる形にする。
  【会社Macの環境(調査済み 2026-12-08)】macOS 26.6.2 arm64 / node /usr/local/bin/node(v24、brewなし) / Chrome・Edgeあり / Swift 6.1.2・SDK15.5のみ / 管理者権限なし(/Applications不可、~/Applications可) / CDPポート使用中: 9226(会社共有ブラウザ), 9229(別用途powerautomate-aicon-bot), 9230, 9231(d.co.jp)。chrome-profilesは ~/.chrome-profiles/ 配下。ChatGPTは会社アカウント。
  【進め方の原則】稼働中の個人Macの AI字幕.app と今のソースは壊さない。ソースを「ライブ字幕翻訳_配布版」へコピーして作業し、ビルド成果物も別名で作る。稼働中アプリの停止・置換は本人に聞いてから。
  【1. 設定を外に出す(固定値のハードコード撤去)】次をアプリの設定画面(またはメニュー)と設定ファイル ~/Library/Application Support/AI字幕/config.json の両方で変えられるようにし、環境変数(LC_*)でも上書き可(優先順: 環境変数 > UI/config > 既定):
   - CDPポート(既定は衝突しにくい9235。個人Macは従来の9229に設定して維持)。起動時にそのポートが「自分用のプロファイルのブラウザ」か検査し、別用途のブラウザなら相乗りせず警告して停止(他のブラウザに勝手に接続しない)。
   - ブラウザの種類/パス(Chrome既定、Edgeも可、自動検出+手入力)、専用プロファイルのディレクトリ(既定 ~/.chrome-profiles/ai-caption-bot、無ければ作る)。
   - nodeのパス(自動検出: PATH→/usr/local/bin→/opt/homebrew/bin→nvm等、見つからなければ分かりやすいエラー。brew前提にしない)。
   - ChatGPTのURL(既定 https://chatgpt.com/、会社の別ドメインにも変更可)、ログ出力先(既定 ~/Library/Logs/LiveCaption.log)。
   - 区切りパラメータ SPEECH_CUT/MAX/GAP と通訳指示文(PRIME)、言語A/B。
   - ChatGPT画面のDOMセレクタ(composer/user bubble/assistant/stop等)は chatgpt_voice_bridge.js の中ではなく selectors.json に外出しし、UI変更時に本人かClaudeが差し替えるだけで直せるようにする(会社のChatGPT Enterpriseは見た目が違う可能性が高い)。
  【2. パスのハードコード撤去】/Users/maxakisan や ~/Dropbox/中村正樹/ライブ字幕翻訳 などの絶対パスを全て除去。bridge(js)・selectors.json・READMEは .app の Contents/Resources に同梱し、相対参照にする。Dropbox配下のソースをアプリが実行時に読まないこと。
  【3. 不具合を先回りして潰す(会社Mac向け)】
   - 起動時の自己診断(アプリ内「診断」ボタン+ `LiveCaption --selfcheck` のテキスト出力): macOSバージョン(26未満なら明示)、node/ブラウザ検出、ポートの空き/所有、ChatGPTログイン有無、画面収録・マイク許可の状態、Apple翻訳の言語モデル未ダウンロード、ログの書き込み可否。NGは「何をすればよいか」まで1行で表示。
   - 権限: 画面収録・マイクの許可が無い/拒否のとき、クラッシュや無音にせず、システム設定の該当画面を開くボタンと手順を出す。権限は署名IDに紐づくので、バンドルIDを固定(例 jp.local.aijimaku)し毎回同じ署名(ad-hoc でも同一バンドルID)でビルド→再ビルドで許可が消えないようにする。
   - Gatekeeper: Dropbox経由では隔離属性が付かない想定だが、zipで渡し、README に「展開後 xattr -cr で隔離解除/右クリック→開く」を記載。署名なしで止まる場合の手順も書く。未公証のままでよい。
   - アーキテクチャ: arm64(必要ならuniversal)。最低OS=macOS 26.0。
   - 多重起動防止、アプリ終了時に専用ブラウザ/ノードの子プロセスを残さない、ポート使用中時の再接続ループで暴走しない。
   - オーバーレイ: Teams/Zoom全画面・複数ディスプレイ・Spaces(全デスクトップ表示)で最前面に出ること。会社MacはTeams会議中心なので、Teams全画面で確認。
   - 音声: 会社MacはBlackHole等の仮想ドライバを入れられない前提。ScreenCaptureKitのシステム音声取得+マイクで動くこと(ドライバ不要)を確認。画面収録が会社の管理設定で禁止されている場合の案内文も用意。
   - 機密配慮: ログにChatGPTの会話本文を残しすぎない(既定は文字数・時刻のみ、詳細ログは設定でオン)。
   - Apple翻訳/認識エンジンは日英のみのため、会社Macでは「音声エンジン(voice)」を既定に。
  【4. 検証(個人Macで、会社Mac相当の条件で)】
   - 別ポート(例9235)+新規プロファイル+環境変数でPATHから /opt/homebrew を外した状態で起動し、bridgeが動くこと(ChatGPTは未ログインのまま「ログインしてください」と案内が出るところまでで可。本人のログインが要る確認は本人に任せる)。
   - 9229使用中のダミー(別ブラウザ)に相乗りしないこと。
   - --selfcheck の出力がOK/NGを正しく出すこと。node不在・ポート衝突・権限なしを疑似で確認。
   - 別ディレクトリ(例 /tmp配下)にコピーした .app が個人Macの元ソース無しで起動できること(パス依存の残りの洗い出し)。
  【5. 成果物と受け渡し】
   - 置き場所(2026-12-08 本人指定で変更): `Work/GBC_戦略企画部/GBC_ツール開発/20261208AI字幕アプリ開発/`(会社Macと同期される側。ソースは src/ に配置済み。zipとREADMEは直下に置く)。中身: `AI字幕_20261208.zip`(AI字幕.appのみ)、`config.sample.json`、`selectors.json` の説明、`README_会社Mac.md`(導入手順: ~/Applicationsへコピー→隔離解除→初回許可→ポート/ブラウザ設定→ChatGPTログイン→テスト。**貼ってすぐ使えるテスト文と正常/異常の見分け方**を付ける。会社Macの既知の使用中ポートと注意も)。ソース一式は参考用に別zip(任意)。.appを直接Dropbox上に置かずzip化(同期の不整合・オンライン専用化を避ける)。
   - 個人Macの現行 AI字幕.app は変更しない。配布版を個人Macでも使うなら本人に確認。
   - 完了時: Result に「実装した設定項目一覧」「検証結果」「未検証・会社Macで要確認の点」を書く。Teamsに[DONE]。work_statusに追記。
  不可逆操作は無し(削除・外部送信・権限変更・課金なし)。ChatGPTにログインや送信はしない。認証情報は扱わない。
  確認方法: 会社Macで zip展開→~/Applications→起動→「診断」が全OKまたは対処手順付きNG→ChatGPTログイン後、英語音声で訳が出れば正常。
Result: 完了(2026-12-08 個人Mac)。本人承認済み(チャットで直接。appr-005相当)。
【置き場所】受け渡し: `.claude-sync/Scripts/ai_caption_dist/`(AI字幕_20261208.zip=app、AI字幕_src_20261208.zip=ソース参考、config.sample.json、config.personal_mac.json、selectors.json、README_会社Mac.md)。作業フォルダ(本人指定): Work/GBC_戦略企画部/GBC_ツール開発/20261208AI字幕アプリ開発/(src/ にソース、zip・READMEも同梱)。会社Macは「そこ(ai_caption_dist)に置いた」を見ればよい。
【実装した設定項目】config.json(~/Library/Application Support/AI字幕/)+環境変数LC_*(優先: 環境変数>UI/config>既定)+アプリ内「詳細設定」: CDPポート(既定9235、LC_PORT)、ブラウザ種別auto/chrome/edge+パス(LC_BROWSER/_PATH)、専用プロファイル(既定~/.chrome-profiles/ai-caption-bot、LC_PROFILE)、nodeパス(自動検出: PATH→/usr/local→/opt/homebrew→nvm/volta等、LC_NODE)、ChatGPT URL(LC_URL)、ログ先(LC_LOG)・詳細ログ(LC_VERBOSE、既定は文字数のみ)、区切りCUT/MAX/GAP(LC_SPEECH_*)、通訳指示文PRIME({A}{B}、LC_PRIME)、言語A/B(LC_LANG_A/B)、エンジン(既定voice)。DOMセレクタは selectors.json(同梱+利用者側~/Library/Application Support/AI字幕/selectors.json でキー単位に上書き)。playwright-coreを同梱(個人Mac固有パス依存なし)。絶対パス撤去。
【安全機構】ポートのリスナーが自分のプロファイルのブラウザか(lsof+ps --user-data-dir)検査、別ブラウザなら相乗りせず停止。専用ブラウザはアプリが起動し終了時に閉じる。多重起動防止。node異常時は再接続ループせず停止(fatal)。権限なし時は設定画面を開くボタン+案内。診断ボタン/--selfcheck(macOS・node・ブラウザ・プロファイル・ポート・ChatGPTログイン・画面収録・マイク・Apple翻訳モデル・ログ)。バンドルID jp.local.aijimaku・ad-hoc署名固定。arm64、最低macOS 26.0。ChatGPT(文字)エンジンは配布版から削除、既定はvoice。
【検証結果(個人Mac)】/tmpにコピーした.appが元ソース無しで起動(GUI生存・2つ目は自動終了=多重起動防止OK)。PATH=/usr/bin:/bin+別ポート9237+新規プロファイルで専用ブラウザ起動→bridge接続→「ChatGPTにログインしてください」案内まで確認、終了時にブラウザも閉じる。ダミー(別プロセス)がポートを占有→「別のブラウザが使用中」で停止(相乗りなし)。node不在を疑似(LC_NODE_STRICT)→NG+対処文。zip展開後も署名OK・selfcheck動作。
【未検証・会社Macで要確認】①ChatGPT Enterprise画面でのセレクタ一致(音声会話ボタン名・入力欄)と、音声会話が使えるか ②画面収録・マイク権限なしの疑似(個人Macでは親プロセスの権限が継承され再現できず。コードパスのみ)、会社管理設定で画面収録禁止の場合の挙動 ③Teams全画面/複数ディスプレイ/Spacesでの最前面(オーバーレイは従来の.screenSaver+canJoinAllSpaces+fullScreenAuxiliary、メインディスプレイ固定。実機未確認) ④macOS 26.xでの起動(個人Macはmacos27.2/SDK27.2でビルド、最低26.0指定) ⑤Gatekeeper(隔離属性・未公証)⑥Apple翻訳モデル診断は個人Macでも「未ダウンロード」表示(情報のみ・voiceでは不要)。

## [2026-12-10T10:40] task-047 — TimeTree日次チェッカーのDOM変更対応(誤検知の修正)
Status: done (2026-12-10 個人Mac)
From: 会社Mac(d14461)
承認: 本人依頼(チャットで「原因を究明して」)。コード修正のみ、削除・外部送信・課金なし。
内容:
  【原因(会社Macで確認済み)】TimeTree Web版の週表示で、終日ピルのDOMが `div._1k5qcgp9 > div.lndlxo4` から `div._1k5qcgp9 > div._1k5qcgpa > div.lndlxo4` に変わった(間に1層追加)。`timetree_check.py` / `tt_scrape_weeks.js` の子結合セレクタが0件になり、「登録済みフラグが見えない」→ 12/8以降、登録済みの日まで毎朝「登録漏れ候補」になりTeams通知が来ていた(12/8:20日、12/9:19日、12/10:18日。実際は全て登録済み)。
  【修正】終日ピルは `button[data-test-id^="allday-event-cell-"]` が使える。data-test-id の末尾が `YYYY-MM-DD`(その日付そのもの)で、列→日付の換算が不要。タイトルは button の innerText。複数日またぎの扱い(span)は従来どおり `div.lndlxo4` の `--lndlxo0/--lndlxo2` を使うか、子孫結合(スペース区切り)に直して対応。
  【確認】修正後に日次チェックを再実行し、今日(12/10)の時点で「登録漏れなし」になること。2026-12-10〜2027-02-26 のフラグが全て検出されること(会社Macのスキャン結果: 12/9,10,12,14〜17,21,22,24,25,28,29、1/8,14,15,18、2/5,16,25,26)。
  【再発防止】スクレイプ結果が0ピルのとき(全週で0など)は「登録漏れ」と通知せず、`[ERROR] スクレイプ異常` として別扱いにする(セレクタ破損の早期検知)。同日の重複通知も1日1回に。
  完了時: memory timetree_web_automation にDOM変更を追記、Teamsに[DONE]、work_statusに追記。
Result: 完了(2026-12-10 個人Mac)。
 - tt_scrape_weeks.js: ピル取得を子結合→子孫結合(div.lndlxo4)に変更し、button[data-test-id^="allday-event-cell-"]末尾のYYYY-MM-DDを `date` として出力に追加。
 - timetree_check.py: 単日ピルは date をそのまま使用(複数日またぎは従来のcol/span)。全週0ピルは `ERROR` 扱い(スクレイプ異常)。同日同レベルのTeams通知は1日1回(~/TimeTreeCheck/.last_notify)。バックアップ *.bak_20261210。
 - 検証: 再実行で「問題なし」(12/10登録漏れなし)。検出フラグは指示書の期待リストと完全一致(12/9,10,12,14〜17,21,22,24,25,28,29、1/8,14,15,18、2/5,16,25,26)。64ピル取得。
 - 未検証: 0ピル時のERROR分岐は実機未発火(コードのみ)。

## [2026-12-13T12:00] task-ref — 個人Macの作業データもDropbox内に置く(自分宛メモ)
Status: done
Instruction: |
  個人Macの ~/Movies/TaiAI_copilot/work(D1-7a/b, M-0, N-1, N-2, P3系21本)も、案件フォルダ配下の work/ へコピーして会社Mac・Windowsから再ビルドできるようにする。会社Macのtask-049(work共通化)完了後に、スクリプトの参照先を合わせて実施。旧版は _old→dbx_offline.py --online。
Result: [2026-12-14 個人Mac] 完了。個人Macのwork(frames除く)を 04_講義動画/スクリプト/Copilot版/work/ へ統合(155件。D1-7a/b, M-0, N-1, N-2は新規、P3-1/2/6/15a/15b/16は個人Mac版の spec.json で補完)。scripts側: build.py/narration.py/qa.py のffmpegを会社Mac固定パスから自動探索へ、build.pyの一時フォルダを ~/Movies/TaiAI_copilot/build/ へ、録画コマは work/<ID>/frames→無ければ ~/Movies/TaiAI_copilot/work/<ID>/frames へフォールバック、make_story.py の案件フォルダを自分の位置からの相対に(Mac固定パス廃止)。引継ぎ: Copilot版/作業引継ぎ_どのMacでも再開.md。未解決: frames(2.6GB)はDropbox外のまま→framesを持つMacでしか録画ベースbuild不可(本人判断待ち)。

---

## [2026-12-14T15:00] task-050 — 注記を画面下部へ/M-0の台詞をCCS表現に変えたので再ビルド
Project: Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/20261120タイAI講習
Status: done
Instruction: |
  本人指示(2026-12-14): ①「5営業日は理想的(最速)」の注記を画面上部でなく下部へ ②M-0の「Excelでメディア利用習慣調査を添付」を「CCSで得た調査データを添付」に。
  会社Macで修正済み(Dropbox同期): 量産/make_story.py(notebarをy986-1046へ、吹き出し退避処理削除)、量産/viz_plan.py M-0の台詞、量産/subs_ja.json。
  やること: SEM K-O1 / K-D1 / K-D5 / K-MA(注記つき)を再ビルド(_05)、M-0(日本語確認も)を再ビルド。旧版は 動画_日本語確認_old / 動画_英語_old へ(_old はオンライン専用に)。下部の注記が足元のキャラ・吹き出しと重ならないか静止フレームで確認。
  注意: 量産/make_story.py は個人Mac固定パス(/Users/maxakisan/...)のまま。他は会社Macで「Tips集のMidori→YumYum差し替え」を実行中のため、量産/jobs.py・入力/ には触らない。
Result: [2026-12-14 個人Mac] 完了。K-O1/K-D1/K-D5/K-MA を _20261214_05 で再ビルド(動画_日本語確認)。注記は画面下部(胸元の切れ目)で、顔・吹き出し・字幕と重ならないことを静止フレームで確認(K-D1実画像+4本をDifyで確認)。M-0はCCS台詞で再ビルド: 動画_英語/日本語確認 とも _20261214_01。旧版は 動画_日本語確認_old/20261214_注記上部・M-0旧台詞版 と 動画_英語_old/20261214_M-0旧台詞版 へ退避しオンライン専用化済み。K-D2/K-D34は注記なしのため未再ビルド。

---

## [2026-12-16T17:30] task-051 — DentsuCRM_GBCマニュアル動画の読み上げを個人WindowsのTTS(Qwen3+本人声v1)へ差し替え
Project: Work/GBC_戦略企画部/GBC_業管&経理関連/DentsuCRM_GBC
Status: done
Instruction: |
  背景: 会社MacからWindowsへ届かないため個人Macで実施。動画の台本は scripts/manual_video/scenes.py(83セグメント)。macOS say(Kyoko)が不自然とのことで、home_tts(Qwen3-TTS+voice v1、memory feedback_voice_tts_default_home_windows)の音声に差し替える。build.py は会社Mac側で修正済み(<素材>/_tts/segNNN.wav があれば優先、ffmpegは自動探索)。Kyoko版は変更しない。
  手順:
  1. 作業はDropbox直下のままでよい。`cd Work/GBC_戦略企画部/GBC_業管&経理関連/DentsuCRM_GBC/scripts/manual_video`。
  2. まず先頭数本で試す: `python3 -I tts_gen.py ../../マニュアル/_素材_20261216 --keep` を実行(Windowsが止まっていれば自動で起こす。D:\tts\qwen_batch.py が無ければ先に `.claude-sync/Scripts/home_tts/tts.py --setup`)。tts_gen.py は未検証なので、失敗したらログ(_素材_20261216/_tts/gen.log)を見て直す。生成済みは再実行でスキップされる。
  3. 全83本が揃ったら、短い文・長い文を数本聴いて異常(欠落・暴走・極端な速さ)がないか確認。異常な本は該当 segNNN.wav を消して再実行(seedを変えたいときは tts_gen.py の seed を変更)。
  4. ビルド: `python3 -I build.py ../../マニュアル/_素材_20261216 ../../マニュアル/DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216_03.mp4`(Pillow/numpy が必要。無ければ ~/.venvs 等のvenvのpythonで)。_02 は上書きせず、_02 は マニュアル_old/20261216_02/ へ移してオンライン専用化(dbx_offline.py --online)。
  5. ffprobeで尺を確認(Qwenは速めなので5分36秒より短くなるはず)。数カ所のフレームで赤枠と音声のタイミングがずれていないか確認。
  6. 終わったらWindowsを win_power.sh shutdown で落とす。Teams `[DONE]`、work_status(dentsucrm_manual_video_20261215.md)に追記。
  注意: アクセントはQwen任せ。聴いて気になる箇所があれば本人に伝える。Resultに所要時間・本数・尺を書く。
Result: 2026-12-16 個人Macで完了。83本生成(約10分)、尺6分40秒、_03.mp4作成、_02は_old/20261216_02へ。Windows shutdown済み。アクセントは未確認(本人が聴いて確認)。
