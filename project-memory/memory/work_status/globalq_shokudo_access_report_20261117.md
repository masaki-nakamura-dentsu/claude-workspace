---
name: globalq_shokudo_access_report_20261117
description: Global Q食堂企画ページ(TASTE-THE-CULTURE, id=765)の前日アクセス取得方法と11/16実績(浜田さん報告用、毎日報告の開始)
metadata:
  type: project
---
Status: in_progress（11/17朝: 11/16分を本人へ報告。以後毎日、前日分を報告する依頼）

## 取得方法（確立・毎日使う）
- 9226(会社Mac dentsuログイン)で新規タブ→同一オリジンで REST。ページ別分析:
  `/sites/globalonedentsu/_api/v2.1/sites/esq365.sharepoint.com,a1f2192f-cc65-40e4-bc07-b340c68f7516,afca1568-87f3-484d-bca9-9403c459f4e6/lists/00867ee3-5d85-4c89-a345-7546b58af33a/items/765/driveItem/getActivitiesByInterval(startDateTime=..,endDateTime=..,interval='day'|'hour')`（`/analytics/lastSevenDays|allTime` も可）。access.actionCount=閲覧数、actorCount=閲覧者数。
- 注意: 日付区切りはUTC。JST日で見るなら interval='hour' で前日15:00Z〜当日15:00Z。作成者・編集者の閲覧も含む(除外不可)。timeSpentは0。ログ(月次AuditLog)は当月分が翌月まで来ないので前日分には使えない。
- プローブ: scratchpad/probe.js（node probe.js "<相対URL>"）。

## 11/16(月・食堂初日)実績
- 閲覧 約54 / 閲覧者 約41人（UTC日）。時間別(JST): 11時16件がピーク（Viva等の告知時間帯か未確認、編集作業とも重なる）。
- 累計(10/27〜11/16) 閲覧182。直近7日 81閲覧/47人。11/16以前の日は0〜24(最大11/9の24)。11/16が単日最大。
Status: in_progress

## 2026-11-17 朝 日替わり投稿の確認
- 自動投稿 launchd `com.nakamura.globalqpost`(~/GlobalQPost/post_daily.js, 11/17〜30の9:00)。11/17 9:00実行: Viva=投稿済(9:02, Global Q名義/9232)、Teams GBC一般=失敗(送信ボタン newMessageCommands-send が8秒待ち2回タイムアウト)。実画面確認: Teams未投稿、チャネル下部に「11/17(火)のメニュー」の下書きが残存。11/16分はTeamsに投稿済み。
- Teams失敗通知がTeamsに来ているかは未確認。次: 原因(添付アップロード未完了の可能性)を見て再実行するか本人判断。
Status: in_progress

## 2026-11-17 Teams投稿完了・再発防止（ユーザー許可: 1〜3を実行）
- 原因: Teamsチャネル投稿の送信ボタンは data-tid なしの「投稿」ボタン。旧セレクタ `newMessageCommands-send` は該当せず。残っていた下書き(画像添付済)を開き「投稿」で送信→件名の存在を確認(11/17分Teams投稿済)。Vivaは9:02投稿済。
- 修正: ~/GlobalQPost/post_daily.js の送信を `getByRole('button',{name:'投稿',exact:true}).last()` に変更+添付プレビュー待ち(バックアップ post_daily_bak_20261117.js)。launchd に各日 9:30 / 10:15 のリトライ枠を追加(状態ファイル+同件名チェックで二重投稿なし)。未検証: 新規作成フローでの実送信(明日11/18 9:00が初回)。
- ユーザー指示(恒常): 投稿が止まっている時は本人に連絡する。→ 毎朝9:00台に投稿状況を確認し、未了ならTeams通知([WAIT])で伝える。
Status: done

## 2026-11-17 アクセスダッシュボード作成（ユーザー依頼: 特設ページ中心、過去のGlobal Q全体数字は載せない）
- Artifact(Dataタイプ) https://claude.ai/artifact/Aem2uJaDuDScVEbcKxMX9v 「TASTE THE CULTURE アクセス」。データ=ファイル2つ(daily.json 10/27〜11/16、hourly.json 11/16JST時間別)をアセットとして登録。構成=一文要約/4タイル(最新日・全日平均・平日平均・累計)/日別棒+平均線/累計線/時間別棒。check=passed。
- 毎日の更新手順(未自動化): 最新の daily.json を作り直し `Artifact action=publish url=… file_path=daily.json asset=true` でアップ→datasets/daily の source.url を新blob URLに `update`＋updated.at。ソース: scratchpad/probe.js の取得クエリ(UTC日、10/27〜前日)。平均は「最新日より前の全日/平日」。
- 未了: 毎朝の自動更新(取得→upload→datasets更新)、浜田さん共有(私は共有設定を変えられない)、時間別の毎日分。
Status: in_progress

## 2026-11-17 毎朝アクセス自動更新・報告投稿の実装（ユーザー指示）
- 指示: 投稿実行に合わせて毎朝自動更新。報告文=「【AI自動投稿】/濱田 香 Kaori Hamadaさま 岩瀬 聡一 Soichi Iwaseさま(@メンション必須)/昨日の特設ページアクセス数は◯PVで、◯UUでした。(前日比+◯PV、+◯UU)/詳細はこちら/ダッシュボードURL」。PV=閲覧数、UU=閲覧者数。
- 実装(~/GlobalQPost/): access_fetch.js(9226でSharePoint ページ別分析→access/daily.json,hourly.json,summary.json) → access_run.sh が claude -p(allowedTools Artifact,ArtifactData)でアセット差替+datasets更新+旧アセット削除 → post_access.js が Teams「Global Q（社内グローバル情報サイト） カフェコラボ企画について」チャットに投稿(@濱田・@岩瀬、二重投稿防止state、DRY=1で確認)。失敗は teams_notify ERROR で本人に通知。launchd com.nakamura.globalqaccess(11/18〜12/1の9:15/9:45/10:30、plist作成済み、bootstrapは claude -p テスト成功後)。SKIP_POST=1 で投稿をスキップ。
- DRY確認: メンション・本文・リンクが正しく入力されることをスクリーンショットで確認。ダッシュボード: artifactは共有済(リンクを知る全員)・他者が編集あり。
- 要確認: ユーザーが10:36に同チャットへ手動で「47UU」と報告済み（API値は11/16=41UU。47は直近7日の閲覧者数と同値）。11/17朝の報告は手動済みのため自動は11/18から。
Status: in_progress

## 2026-11-17 午後 無人実行(方式1)確定・launchd登録
- 41UUで確定(ユーザー修正済)。ダッシュボード更新は claude -p を `--permission-mode bypassPermissions --tools "Artifact,ArtifactData,ToolSearch,Read"` で無人実行(アセットupload確認を回避。ユーザー承認済)。SKIP_POST=1 でテスト成功(「完了」)。
- access_run.sh の完了判定バグ修正(出力が「完了」始まりのときだけ dash_*.done)。launchd com.nakamura.globalqaccess を bootstrap(11/18〜12/1の9:15/9:45/10:30)。初回本番=11/18。
Status: in_progress

## 2026-11-18 初回本番9:15失敗→手動で復旧・投稿(10:04)
- 9:15失敗: access_run.sh の claude -p(--tools Artifact,ArtifactData,ToolSearch,Read)で「Artifact/ArtifactDataが使えない」(ToolSearchで見つからず)。投稿前で停止。ダッシュボードは対話セッションで更新(11/17分 32PV/20UU)、旧アセット削除済み。
- 10:04 濱田・岩瀬さんへ投稿済み(32PV/20UU、前日比−22PV/−21UU+初速コメント付き)。state: access_2026-11-17.done, dash_20261118.done を手動作成(9:45/10:30リトライ抑止)。
- 修正: post_access.js の二重投稿チェックが入力欄の残下書きを誤検知→チェック前に入力欄を全消去。COMMENT環境変数で分析コメント追記可。
- 未解決: 無人 claude -p でArtifactツールが使えない原因(明日9:15に再発の恐れ)。明日の自動実行前に方式を直す必要あり。
Status: in_progress

## 2026-11-18 10:10 再発防止(無人claude -pでArtifactツールが使えない問題)
- 原因特定: `claude -p` は環境変数 CLAUDE_CODE_ENTRYPOINT=claude-vscode があるときだけ Artifact/ArtifactData ツールが出る(env -iで切り分け: ENABLE_CLAUDEAI_MCP_SERVERS=false/SESSION_ATTENDED/ENABLE_TASKS は無関係)。11/17のテスト成功はVS Codeセッションから実行して変数を継承していたため。launchdには無いので11/18 9:15は失敗。
- 修正(access_run.sh、バックアップ access_run_bak_20261118.sh): ①ENTRYPOINTを明示export ②NOW(現在時刻)をプロンプトに渡す ③更新後にdaily/hourlyを再getし source.url==新アセット・updated.at==NOW を検証、全て通ったときだけ最終行「VERIFIED <対象日>」を出力 ④スクリプトは `grep -qx "VERIFIED <対象日>"` が無ければ投稿せず失敗通知(=ダッシュボード更新が確認できない限り報告しない)。
- 検証: env -i(launchd相当)+SKIP_POST=1 で2回通しテスト成功(DB構造も正常)。残り: 明日11/19 9:15の実運用初回。
Status: in_progress

## 2026-11-19 初の自動実行(9:15)で報告投稿失敗→復旧
- 9:15: ダッシュボード更新は VERIFIED 2026-11-18 で成功(ENTRYPOINT修正が有効)。post_access.js が「ERR chat leaf count=0」で失敗→[ERROR]通知。
- 原因: Teams読込が遅く、15秒待ちではチャット一覧(treeitem)が未描画。チャット名・サインインは正常(一覧には「Global Q（社内グローバル情報サイト）　カフェコラボ企画について」が1件)。
- 修正: post_access.js の leaf 取得前に waitFor 90秒を追加(バックアップ post_access_bak_20261119.js)。access_run.sh 再実行で11/18分(14PV/8UU、前日比−18PV/−12UU)を投稿済み。
Status: in_progress（11/20以降の自動実行を見守る）

## 2026-11-27 10:41 報告投稿失敗→復旧（[[globalq_shokudo_access_report_20261117]]）
- 9:45/10:30 の post_access.js が「chat leaf count=0」。原因: 会社Mac 9226 の Teams がチャット一覧の「未読」絞り込みONのまま(誰がONにしたかは不明)で、投稿先が一覧に出ない。
- 修正(~/GlobalQPost/post_access.js、バックアップ post_access_bak_20261127.js): 絞り込みがONなら外す+成功時 process.exit(0)(送信後に終了しないことがあった)。
- 11/26分(21PV/19UU、前日比+11/+11)を10:41に投稿、Teamsで読み直して確認。
- 未検証: 絞り込みONの状態からの新コードの動作(次に起きたときに log の "unread filter off" で確認)。
Status: in_progress（自動実行は12/1まで）
