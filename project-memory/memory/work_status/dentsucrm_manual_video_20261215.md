---
name: dentsucrm_manual_video_20261215
description: DentsuCRM_GBC操作マニュアル動画化(日本語ナレ付き・5分以内)と拠点追加要望の対応案。撮影が途中で止まっている
metadata:
  type: project
---
Status: in-progress (拠点要望の実装は一部完了・公開待ち / 動画の作り直し依頼あり) (2026-12-15)

- 依頼: マニュアル未作成のため新規に動画化。条件=公開版アプリの画面、日本語音声、5分以内、1画面ずつ「どこにどう入れるか」。
- 道具: ffmpeg=imageio_ffmpeg(~/dentsuDropbox Dropbox/中村正樹/.venv)、音声=say Kyoko。
- 撮影: 会社アカウント(9226)で公開版を開く。frame内のDOM取得(evaluate/locator)が固まる。スクショは撮れる。アプリは約1.7倍に拡大され右端が見切れる(タブ④が出ない)。座標クリックはタブが切り替わらず。
- 一覧は「自分の担当案件」が0件で空。新規案件ボタンは画面幅が足りないと見えない。
- テスト案件(D-001526)は味の素名義の入力あり。動画に出すときは要注意。
- 拠点追加要望の回答案: メモ/DentsuCRM_GBC_拠点からの追加要望_対応案_20261215.md

## 完成(2026-12-15 夜)
- 動画: DentsuCRM_GBC/マニュアル/DentsuCRM_GBC_新規案件登録マニュアル動画_20261215.mp4(3分50秒、Kyoko音声、静止画+赤枠、19シーン)。
- 撮影の要点: frame内DOMは data-control-name で取れる。アプリ座標は frame幅(約3200)→ページ幅1600で0.5倍、クリックは上部バー分+48px。CDPでDPR2・1600x900に固定。lib=scratchpad/lib.js(cap.js/build.py)。
- 撮影用の架空案件 D-001529 はサイトのごみ箱へ(削除済み)。D-001526(味の素名義テスト)は未対応=「非表示にして良い」と言われたが方法未確認。
- 拠点要望の決定: 駐在員は他拠点の案件も閲覧OK/メール宛先に拠点リーダーも含める/拠点リーダーリストは後日共有。
- 次: リーダーリスト受領後、設定リスト+アプリの「自拠点の全案件」表示、Power BI拠点別ページ、登録後の類似案件メール(フロー)。

## 2026-12-15 夜 実装(リーダーリストは未受領のまま、設定に入れる前提で作成)
- 設定リスト(SP)に OfficeLeaders(空・書式 メール=国,国;メール=国)と ServiceDocs(空・サービス名=URL;…)を追加。
- アプリ: powerapps_gen/gen_v8.py(v7に重ねる)→ powerapps_yaml_v8_未公開/。一覧に「自拠点の全案件」追加、リーダーは既定がこちら。リーダー以外は直近登録の拠点が自拠点。**未公開**(Studio経由の反映・公開が必要。Studioで compile 未確認)。
- フロー: DentsuCRM_登録後の類似案件メール(scripts/make_flows_v3.py)。同クライアント/同提供サービス完了案件各5件+リーダー宛先+資料リンク。テストで送信成功(宛先はaicon+中村固定、件名【テスト】)、テスト案件D-001530は削除。**Stopped**。本番化=make_flows_v3.py の TEST=False にして FLOW_STATE=Started。登録者aiconの案件は送らない。
- Power BI: モデルに登録日時/更新日時と拠点別9指標(年間新規登録数・仕掛中・受注・失注・勝率・直近30日新規/更新・最終更新・未更新日数)、レポートにp6「拠点別 登録・更新状況」を追加、更新済(scripts/pbi/model_v2_office.py, report_v3_office.py)。注意: 拠点・国が空の案件が大半(SF取込分)で拠点別が空になる/直近30日更新はSF取込で全件が更新扱い(477)。拠点・国の補完を要検討。
- 動画への指摘(本人): ①赤枠を拡大縮小などで動かす ②プルダウンを開いた様子を細かく紹介 ③更新手順(一覧→案件を押して開く→編集)を追加。前回の素材: scratchpad 535047842485 の lib.js/cap.js/build.py/shots(赤枠は撮影時に焼き込み。動かすには枠座標を別持ちにして動画側で描画)。未着手。

## 2026-12-15 夜(続き) v8公開 — Status: in-progress(本人がMacを終了)
- v8公開済み(公開版の一覧に「自拠点の全案件」を確認)。gen_v8.pyのApp.OnStart式のエラー(As e)を修正し、拠点が空の案件は自拠点に含めない条件を追加。公開版yaml=powerapps_yaml、旧版=powerapps_yaml_old/20261215。Studioは about:blank に移して編集ロック解除済み、MCPドライバ停止済み。
- リーダーリストは未受領のため、設定 OfficeLeaders は空のまま(受領後に登録)。
- 未着手(順番): ①SharePointトップのダッシュボードリンクを公開後のPower BIアプリURLへ ②動画の撮り直し(赤枠は座標を別持ちにして動画側で拡大縮小/プルダウン展開を細かく/更新手順=一覧→案件を開く→編集を追加。v8の一覧で撮る) ③Power BIをページ構成から再設計(拠点長視点: 自国の状況・勝率・扱い高を一覧。博報堂チェック時のデザイン、visual-design-principles/dataviz、文字被り修正)→動画も取り直し。

## 2026-12-16 ① 完了
- SPトップ(Home.aspx)のダッシュボード画像リンクを、公開済みPower BIアプリ(DentsuCRM_GBC, appId 246d5dc7-2a42-44d8-9251-1ff8a39d6e37)へ差し替え: https://app.powerbi.com/groups/me/apps/246d5dc7-2a42-44d8-9251-1ff8a39d6e37 。公開済み。バックアップ=data/backup_sp_home_20261216.json。canvasはHTMLで返るため savepage にはcontroldata+webpartdataをJSON配列に組み直して渡す(scratchpad sphome3.js)。
- 注意: アプリのAudience(users)が空表示。閲覧者への権限付与は未確認。
- 次: ②動画撮り直し → ③Power BI再設計

## 2026-12-16 ② 完了(動画撮り直し)
- 新動画: DentsuCRM_GBC/マニュアル/DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216.mp4 (5分36秒、Kyoko、72セグメント)。旧版=マニュアル_old/20261215/(オンライン専用)。
- 赤枠は動画側で描画(対象へ滑らかに移動・拡大縮小+脈動、小さい対象はカメラが寄る)。プルダウンは開いた一覧を項目ごとに枠で説明、カレンダー操作、更新手順(一覧→開く→直す→保存→黄色表示→変更履歴→一覧へ)を追加。
- 撮影・組立ツール: scripts/manual_video/(lib.js, captureA.js=新規登録, captureB.js=一覧・更新, captureC.js, scenes.py=台本, build.py)。素材=マニュアル/_素材_20261216/(shots, meta*.json)。再生成: `.venv/bin/python build.py <素材> <出力mp4>`。
- 撮影の要点: 9226(d.co.jp)で公開版を新規ページ+CDP(1600x900,DPR2)で開き15秒待つ。frame内rectは画面の1/2換算ではなく frame座標=クリック座標(y+48)。スクショは Playwright の page.screenshot を使わず CDP Page.captureScreenshot(clip)。
- 撮影用の架空案件 D-001531(サンプル商事・Ace cook名義)を作成。動画確認後に削除予定(未削除)。

## 2026-12-16 ③ Power BI 拠点長視点に再設計(公開済み)
- モデル: scripts/pbi/model_v3_leader.py(Group売総(外貨)・状況/ピッチ年/結果入力待ち・為替・案件国/競合/獲得/勝因敗因/サービスの展開表)、model_v3b_alloc.py(複数国案件の金額を国数で按分)、model_v3c_zero.py(0を空白でなく0表示)。更新(refresh)は本日手動2回。勝ちの定義=進行中(受注済み)+完了・成立、負け=完了・不成立、勝率=勝ち÷(勝ち+負け)。
- レポート: scripts/pbi/report_v4_leader.py で7ページ(国別サマリー/国どうしの比較/勝率の内訳/進行中の案件/クライアント別/登録・更新状況(事務局向け)/案件一覧)。種別名は barChart/columnChart(stacked*は不可)、syncGroupは visual内。拠点・国は空が大半のため国=市場(案件国)で集計。
- Powerアプリ「DentsuCRM_GBC」を12/16 09:33に更新公開(対象ユーザーは変更なし)。SPトップのダッシュボード画像リンクはアプリURLのまま有効。
- 本人フィードバック(動画): ①リストの国プルダウンは文字入力で絞れない(入力画面側のプルダウンのみ可)→台本に「スクロールして選ぶ」と明記 ②赤枠は大きさを変えず、点線がネオン風に周回する表現へ変更。
- 動画にPower BIの章を追加(pbi_p1〜p7のスクショ)。最終ビルドは build.py。

## 2026-12-16 完了 — Status: done(①②③) / 残り=リーダーリスト受領待ち
- 最新動画: マニュアル/DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216_01.mp4(赤枠=大きさ不変の点線が周回、国プルダウンは「スクロールで選ぶ」、Power BIの章を追加)。同日1回目版は マニュアル_old/20261216/。
- 撮影用の架空案件 D-001531 はサイトのごみ箱へ(削除済み)。
- 未了: OfficeLeaders(リーダーリスト)受領後に設定へ登録。動画の「国プルダウンは文字入力で絞れない」→必要なら一覧側も検索可能なプルダウンに改修を提案。
- 登録済みの要確認: ArgentinaなどPower BI「拠点・国」列は空が大半 → 国=市場(案件国)で集計。

## 2026-12-16 一覧の国プルダウンを検索入力可に改修 — Status: in-progress(yaml修正済・未公開)
- powerapps_yaml/Screen1.pa.yaml の lstCountry を Classic/DropDown → ModernCombobox(文字入力で絞り込み可)に変更。絞り込み式に IsBlank(lstCountry.Selected.Value) を追加(×で空にしても全国表示)。旧版=powerapps_yaml_old/20261216_国検索前。
- 未実施: Studio経由の反映・公開(compile確認含む)。gen_v8.py側は未反映(再生成すると戻るので注意)。動画の「国はスクロールで選ぶ」の台本・撮り直しも公開後に要修正。

## 2026-12-16 午後 国検索入りアプリ公開+動画修正 — Status: done
- Studio(aicon)でlstCountry=ModernCombobox版を compile→公開済み。公開版で「ja」入力→Japanのみに絞れることを確認。ツール=/Users/d14461/pa_tools(drv.py+mc.sh。パスに空白があるとmc.shが動かないため空白なしの場所に複製。noopen/openでブラウザ起動を封じる)。Studioタブは閉じ済み・ドライバ停止済み。pub.jsは公開ボタンのラベルが「公開」に変わっていたため修正。
- 動画: 赤い点線のぼかし(ドロップシャドウ)を廃止し、くっきりした点線のみに(build.py)。Power BI章の枠座標をスクショ実座標(1516x852)で再定義(scenes.py の P())。国プルダウンの場面を「スクロール/文字入力で絞り込み/選ぶと一覧が絞られる」に差し替え(captureB2.js、b03/b03b/b03c)。最新=マニュアル/DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216_02.mp4、_01は マニュアル_old/20261216_01/。
- 注意: gen_v8.pyは未更新(再生成すると国プルダウンが旧式に戻る)。build実行は ~/.venvs/thaiai/bin/python。

## 2026-12-16 gen_v8.pyに国検索を反映 — Status: done
- gen_v8.py に lstCountry=ModernCombobox化+IsBlank条件を追加。再生成(v4_base→gen8)で国プルダウン部は公開版yamlと一致。残差は公開版(サーバー整形)との書式差のみで、以前から同じ。

## 2026-12-16 夕 音声を個人WindowsのTTS(Qwen3+v1)へ差し替え — Status: blocked(Windowsへ届かない)
- 方針: scenes.py の83セグメントを win/qwen_batch.py で一括生成→build.py の say() を wav読込に差替→新版mp4(_03)。
- 会社Macから win_power.sh wake を実行したが、ラズパイ中継(Tailscale 100.96.219.107:8090)・192.168.0.11 とも不達(会社Macは自宅LAN/Tailscale外)。生成未着手、動画は無変更。
- 次: 個人Mac経由(relay inbox→承認)で実行するか、Tailscaleが使える環境で再実行。
- (追記) 個人Mac経由に切替: relay personal_mac_inbox task-051(pending) + approvals/pending/appr-006.md を作成し、ペトへ承認依頼を送信済み(会社Mac9230経由)。build.py は _tts/segNNN.wav 優先+ffmpeg自動探索に修正(旧=build_bak_20261216.py)、scripts/manual_video/tts_gen.py(未検証)を追加。承認後に個人Macが生成→_03を作る。

## 2026-12-16 夜 task-051 個人Macで実行 — Status: done
- tts_gen.py で83本をQwen3+本人声v1で生成(約10分、異常なし、0.11〜0.20秒/字)。_tts/segNNN.wav 合計5分56秒。
- build.py を絶対パス指定で実行(相対パスだとconcatのlist.txtが二重解決され失敗する)→ DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216_03.mp4(6分40秒、43MB)。
- _02 は マニュアル_old/20261216_02/ へ移動(Dropboxオンライン専用状態)。Windowsはshutdown予約済み。
- 注意: Dropbox上の scripts・_素材 が0バイトのplaceholderだったため open -g で事前DLが必要だった。
- 未実施: 実際に聴いてのアクセント確認(本人確認待ち)。

## 2026-12-16 夜 音声をWindows TTS(Qwen3+v1)に差し替え — Status: done(聴取確認待ち)
- 個人Macで実施(task-051/appr-006)。83本生成(約10分)、尺6分40秒(Kyokoの5分36秒より長い)、マニュアル/DentsuCRM_GBC_案件登録・更新マニュアル動画_20261216_03.mp4。_02は マニュアル_old/20261216_02/。Windows停止済み。アクセントは未確認。

## 2026-12-16 夜 フィードバック会(13:00録画)の文字起こしと修正方針 — Status: in-progress(本人判断待ち)
- 録画=OneDrive-電通/レコーディング/DentsuCRM_GBC フィードバック会-20261216_130052-会議の録音.mp4(31分54秒)。mlx_whisper(large-v3-turbo)はffmpegをPATHに渡す+--condition-on-previous-text False でないと途中から「タイト」ループになる。文字起こし=DentsuCRM_GBC/メモ/DentsuCRM_GBC_フィードバック会_文字起こし_20261216.txt(固有名詞に誤りあり)。
- 会議の要点: 1/20キックオフ(1月分はExcel継続・デモのみ)、見える化(拠点別件数/進行中)、類似案件提示(SF風)、閲覧権限3層(事務局/拠点リーダー/担当者)、勝ち負けより「何をやっていて利益がいくらか」=ピッチ限定でなく案件管理、APACファイナンス(OB/RF3)との連携構想。動画(10:11〜16:57)は会議内で再生され、音声・内容への直接の指摘は無し。

## 2026-12-16 夜 本人指示: アプリ/PowerBI/SharePointを先に直し、固まってから動画を1回で撮り直す — Status: in-progress(計画のみ・未着手)
- 本人指示(フィードバック会を受けて): 優先は動画でなく「アプリ・Power BI・SPサイト」。①登録時に「ピッチか否か」を判別する場所が必要。既存の ピッチ種別(Offensive/Defensive/Unknown)を「ピッチ体制」タブの先頭付近へ移し、選択肢に「指名(Assigned)」を追加。②岩田さん作成ダッシュボード(会議20:24〜)を参考に、今足りないものを入れる。
- 岩田ダッシュボードの特徴(録画フレーム): 日経(APAC)案件トラッキング。サマリー/市場別トラッキングのタブ、市場・クライアントTier(Tier1〜3 87社)のプルダウン、「通期計画までの残額」(26OB・26RF3の残り、差分、前年差)、RF更新履歴、Finance全日系Normalised(参考)、12市場グラフ比較、実績に対しOB/RF3の達成率。クライアント別にプラクティス(メディア/クリエイティブ)まで分解。FinanceデータはAPAC(ヤムさん)から入手と言及。
- 実装計画(順番):
  1. SP: 案件の「ピッチ種別/Pitch Type」(Choice)に「Assigned/指名」を追加(build系スクリプト・choices.json・sp_choices.json も合わせる)。※競合グループ側の選択肢「競合グループなし（指名・競合回避）/Assigned without pitch」は残すか整理を検討。
  2. アプリ: powerapps_yaml/DealScreen.pa.yaml の f_PitchType(1301行付近・Items 1312行・DefaultSelectedItems 1309行・変更検知94行)を、タブ2(クライアントブリーフ)→タブ3(ピッチ体制)の先頭へ移動し、Items に "Assigned/指名" を追加。必須残り/タブ数字の集計(タブ別必須の定義)も移動に合わせる。Screen1 の「要入力」(174行)は変更不要。powerapps_gen/gen_v8.py にも反映(再生成で戻るため)。公開手順=/Users/d14461/pa_tools(drv.py+mc.sh)、aicon、Studio。
  3. Power BI: ピッチ種別から「ピッチ案件フラグ」(Offensive/Defensive/Unknown=ピッチ、Assigned=非ピッチ)を追加。勝率はピッチ案件のみで算出し、指名は「案件数・受注・売総」に含める。全ページに「ピッチのみ/指名含む」スライサー。ダッシュボードを「何をやっていて利益がいくらか」軸(案件数・仕掛中・受注・売総・月別見込=通期の積み上げ)に再編し、勝率は拠点リーダー向けの副次指標に。岩田型の追加: 市場別トラッキング、クライアント(Tier)別、通期見込までの積み上げ(月別見込リスト活用)。OB/RF3はCRMに無いので「Financeデータ連携は後日」とし、欄だけ設計。
  4. SPサイト(Home等): ダッシュボードは拠点リーダー向けと明記、権限3層(事務局/拠点リーダー/担当者)の説明、OfficeLeaders(リーダーリスト受領後)の登録。権限設計の実装(一覧は担当者=自分、リーダー=自拠点、事務局=全件。ダッシュボードはリーダー・事務局のみ)は別途設計→本人確認。権限変更は事前確認。
  5. 最後に動画を1回で撮り直し(ピッチ種別の場所移動・Assigned・ダッシュボード章の組替え・約5分に短縮)。音声は _03 と同じ個人WindowsのTTS(個人Mac経由、tts_gen.py)。
- 未決(本人確認): ①「指名」の表記(Assigned/指名 でよいか)②競合グループの「Assigned without pitch」との二重性 ③権限3層の実装方式 ④OB/RF3の取込時期。
- 参考: フィードバック会の録音=OneDrive-電通/レコーディング、文字起こし=DentsuCRM_GBC/メモ/…フィードバック会_文字起こし_20261216.txt。

## 2026-12-16 夜 実装計画1・2を完了(公開済み) — Status: in-progress(次=3 Power BI)
- 本人指示(今回): 名称は「ピッチ/指名」、選択肢 Assigned/指名。指名なら必須を減らし他欄は非表示、競合グループは裏で「競合グループなし（指名・競合回避）」。一覧はクライアント名でも絞り込み。担当者の拠点・国はログイン者で初期値(中村=Japan)。権限3層の方式はClaudeが考える。**利用者一覧(権限+国)は本人が後日渡す**。
- SP: 案件.PitchType に Assigned/指名 追加(列の表示名は「ピッチ種別/Pitch Type」のまま)。設定リストに行 UserOffice:masaki…=Japan(1人1行・値=国)。
- アプリ: powerapps_gen/gen_v9.py で反映し公開。公開版yaml=powerapps_yaml、直前版=powerapps_yaml_old/20261216_ピッチ指名前。公開版で確認済(欄の表示切替、必須20→13件、保存値、クライアント名検索、拠点=Japan)。テスト案件D-001532はごみ箱へ。
- 指名で非表示/必須外: ピッチ実施日・結果判明日・競合・獲得グループ/エージェンシー・勝因敗因・完了時の提案書必須。ブランド名は必須のまま。
- 公開手順の注意: 9229の他タブ(SP/Teams)が固まると playwright の connectOverCDP がタイムアウトする → Studioタブへ直接CDP(authoring の /v3…/embed/ フレームで isolatedWorld)で 保存・公開ボタンを押せた。compile の表示が「Validation FAILED(警告10のみ)」でも反映される(確認は別フォルダへ sync して grep)。Studio読み込み完了前の sync は「No files」。
- 権限3層の案(本人へ提示、未実装・権限変更は事前確認): 事務局(HqUsers)/拠点リーダー/担当者。利用者一覧受領後、設定の1人1行(UserOffice:・Leader:)に登録(OfficeLeaders 1行方式は255文字上限で溢れるため切替)。制御はアプリの表示と Power BI アプリの対象ユーザー(リーダー+事務局)で、案件単位のSP権限は付けない(他拠点閲覧OKの決定と整合)。
- 次: 3 Power BI(指名=非ピッチ、勝率はピッチのみ、スライサー「ピッチのみ/指名含む」ほか) → 4 SPサイト → 5 動画撮り直し。3の前に、既存案件で競合グループ=指名なし選択のものを指名へ直すか件数を確認。

## 2026-12-16 午後 実装計画3(Power BI)+拠点長・閲覧範囲 — Status: in-progress(権限付与は本人の了承待ち、次=4 SPサイト→5 動画)
- Power BI: scripts/pbi/model_v4_assigned.py(受注区分=ピッチ/指名、案件の年、勝率はピッチのみ、受注売総は勝ち案件の月別見込)+report_v5_assigned.py(8ページ、通期の売総利益を追加)。更新・アプリ更新済(14:48)。指名扱い=57件(競合グループ「指名・競合回避」、データは書換えず)。Tier・OB/RF3は未対応(CRMにデータなし)。
- 拠点長: アメリカ小池/UK横野/インド逆瀬川/インドネシア富岡/韓国小出/シンガポール福山/タイ山口/台湾稲坂/中国崔/ブラジル依田/ベトナム伊藤/マレーシア奥富。変更があれば本人が連絡。
- 設定リストに UserOffice:<メール>=国、Leader:<メール>=国 を167行登録(駐在員73名、dentsu.com+dentsu.co.jp。出所=Global Q 駐在員リスト2026年10月+SharePoint人名検索)。
- アプリ: gen_v10.py を公開(15:15)。担当者=自分の担当+自拠点(拠点空は市場で判定)、リーダー・事務局=全件。指名は提案書の必須記号なし(添付は可)。公開版yaml=powerapps_yaml、直前=powerapps_yaml_old/20261216_閲覧範囲前。一般担当者アカウントでの実機確認は未実施。
- 未実施(権限変更=要了承): サイトの共有(73名)、Power BIアプリの対象ユーザー(拠点長12名+事務局)。制限はアプリの表示のみでSPリスト直開きは可能。
- 類似案件メール(Stopped)は本番化前に、担当者宛てには自拠点の案件だけを載せる修正が必要。
- 作業メモ: 9229はplaywrightのconnectOverCDPが固まる→自分の新規タブを直接CDPで操作(スクショはfocus emulation+bringToFront)。

## 2026-12-16 午後 計画4(SPトップ)完了 → 計画5(動画撮り直し)へ — Status: in-progress
- Home.aspx: ダッシュボードのカードを「拠点長・事務局向け」に差替(SiteAssets/home/card_dash_leader.jpg)、下に役割別の閲覧範囲(担当者/拠点長/事務局)と指名の登録方法を追加し公開。直前の控え=data/backup_sp_home_20261216_01.json。
- 本人の指示の「店長」=拠点長。権限付与(サイト共有73名・Power BI閲覧)の可否は未回答のまま(実行しない)。

## 2026-12-16 午後 計画5(動画撮り直し)引き継ぎ — Status: in-progress(撮影は未着手)
- 素材の道具: DentsuCRM_GBC/scripts/manual_video/(captureA/B/B2/C.js, lib.js, scenes.py=台本83場面, build.py, tts_gen.py)。前回素材=マニュアル/_素材_20261216、最新版=…_20261216_03.mp4(6分40秒)。
- 直す点: ①冒頭にSPトップ(役割別の閲覧範囲、ダッシュボードは拠点長・事務局向け) ②「ピッチ/指名」はタブ3の先頭。指名を選ぶと日付・競合・勝因敗因が非表示、提案書は添付可 ③一覧の表示範囲: 担当者には「全案件」が出ない、拠点長・事務局のみ ④一覧検索はクライアント名でも可、拠点・国はログイン者で初期値 ⑤Power BI章を新8ページで撮り直し(ピッチ/指名スライサー、通期の売総利益) ⑥目安約5分。
- 音声: _03と同じ個人WindowsのTTS(個人Mac経由=relay personal_mac_inbox+approvals、本人の承認が必要)。
- 撮影ブラウザ: d.co.jp(9226)。アプリは別プロセスのframeなので前回のcaptureの方式を使う。撮影用の架空案件は撮影後にごみ箱へ。
