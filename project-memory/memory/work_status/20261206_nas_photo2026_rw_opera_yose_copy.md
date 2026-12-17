# 2026-12-06 NAS Photo_2026- 書き込み可化 + オペラ寄席(12/4)コピー
Status: in_progress（コピー実行中。完了確認後 done にする）
- NASの実体=ラズパイ(ssh raspi, Tailscale 100.96.219.107)のSamba。共有は全て read only=yes かつ NTFSを ro マウントだった（誤操作防止）。
- 本人の明示依頼で Photo_2026- のみ rw 化: /etc/fstab を `rw,uid=1001,gid=1001`(maxakisan)、smb.conf を `read only = no`。バックアップ /etc/fstab.bak_* /etc/samba/smb.conf.bak_*。
- 失敗した案: force user=masaki は NT ACL チェックで拒否(Permission denied)。uid=1001 に合わせて解決。
- 他の共有(Photo_-2019 等)は ro のまま。
- Macは `mount_smbfs //maxakisan@100.96.219.107/Photo_2026- ~/nas_rw`（open smb:// だと再マウントに失敗することがあった）。
- コピー: SSD "Extreme SSD"/ATEM_Mini(91GB) → Photo_2026-/Photos/2026/20261204オペラ寄席動画撮影/ （rsync、`._*`除外）。ログ: scratchpad/copy_opera.log

## 追記 2026-12-06 午前: 編集準備（Long作成）
- コピー: ATEM(91GB)→NAS 実行中(rsync, ログ scratchpad/copy_opera.log)。終わると自動で2本目(iPhone MOV+wav)が走る(copy_opera2.log、DONE_SECOND)。
- 今回の撮影: 12/4(金)。ATEM ISO(CAM1〜4)は同尺3348.3s・フレーム同期済み(マルチカム同期不要)。会場wav 20261204_182554.wav(5834.85s)は ATEM t=0 が wav 2485.667s。IMG_0152 2.MOV は IMG_0152.MOV と同一(重複)。
- カメラ: CAM1=望遠, CAM2=中央ミドル, CAM3=中央後方ワイド, CAM4=左後方ワイド(左端に鏡の柱)。出演: ピアノ・マリンバ・歌手(青/紺ドレス等)・着物の男性。
- 拍手(曲の区切り候補・ATEM時刻): 3:03, 9:28, 14:18, 27:04, 30:20, 34:01, 37:48, 41:55, 48:35, 終盤53:11〜55:25。21分台は長い静寂(MC/語り?)。
- 方針(前回踏襲): 区切りで数秒〜数分間隔、主に望遠(CAM1)、激しく動く部分は使わない。音声=会場wav。写真(矢地さん)は未着。左カメラ(CAM4)にカメラマン映り込み→使用区間を避ける/スケールで追い出す。
- 手法: FCP7 XML(xmeml)で各カット個別クリップをV1に並べ、Premiereに読み込む(10/18方式。マルチカム不要)。PprBridgeは11/24に退避中(バックアップ ~/pprbridge_backup_20261124、Premiere 2027)。復元要。
- SSD再構成(未実施): コピー完了後に SSD/2026/20261204オペラ寄席動画撮影/ へ全データを移動(ATEM_Mini中身+wav+IMG)。
- 解析物: scratchpad/an/ (kf1-4.npy=キーフレーム160x90, sync.py, seg.py, analyze.py)
Status: in_progress

## 追記 2026-12-06 昼前: Longカット割り第1案まで完了
- カメラマン映り込み: CAM4(左後方)の前に人物が立つ区間 約1315〜1911秒(22〜32分)と3080〜3342秒付近。CAM4はこの区間(膨張後 計841秒)を使わない設定。plan.py の bad4。
- 望遠CAM1の揺れ: キーフレーム(1秒)位相相関 inst1。区間平均<13かつ最大<40のみ採用。結果: 122カット/平均27秒、CAM1 36%・CAM2 34%・CAM3 23%・CAM4 7%。
- 生成物(scratchpad/an/): plan.json(カット表), build_xml.py(`python3 build_xml.py <SSDイベントフォルダ> <出力.xml> <シーケンス名>`でFCP7 XML、60fps、V1=ISO各カット、A1/A2=会場wav in=2485.667s)。
- 残: (1)NASコピー完了確認(rsync2本)→サイズ突合 (2)SSD再構成: SSD/2026/20261204オペラ寄席動画撮影/ へ ATEM_Mini中身+wav+IMG_*.MOV(IMG_0152 2.MOV除く)を移動 (3)build_xmlを最終パスで実行→SSD/…/Premiere/に保存 (4)PprBridge復元(~/pprbridge_backup_20261124、Premiere 2027)→new-project+import XML、または本人にXMLを読み込んでもらう (5)Longの確認(サムネ)。
- scratchpad(an/)は消える可能性あり。plan.py/build_xml.py/analyze.py/extract.py は再作成が必要なら上の仕様で。

## 追記 2026-12-06 昼: コピー完了・SSD再構成完了・XML生成
- NASコピー完了: 38ファイル/104.7GB、SSDとサイズ完全一致(IMG_0152 2.MOV=重複はSSDルートに残置、NAS未コピー)。NAS: Photos/2026/20261204オペラ寄席動画撮影/。矢地さん写真は未着(届いたら 20261204寄席オペラ@霞町音楽堂_YAJさん撮影 を同階層に)。
- SSD再構成済: SSD/2026/20261204オペラ寄席動画撮影/ に ATEM素材・wav・IMG_*.MOV(26点)を集約。ATEM_Mini フォルダは削除。
- 生成: 同フォルダ/Premiere/オペラ寄席20261204_Long_取込用.xml (FCP7 XML, 122カット)、Long_カット表.json。
- Premiere 2027 で XML を `open -a` で開いた(起動確認のみ、画面は未確認)。PprBridgeは未復元。次: 本人がPremiereで読み込み結果を確認→.prprojを SSD/…/Premiere/ に別名保存→サムネで確認→FB対応。
Status: waiting(Premiereでの取り込み確認待ち)

## 追記 2026-12-06 午後: Long作り直し(題字・曲名・イントロ・スタッフロール込み)
Status: in_progress
- 作業フォルダ: Photographer/2026/20261204寄席オペラ撮影/ (01_台本進行=進行表・台本・チラシPDFをDownloadsからコピー済、02_Premiere/素材=字幕song_01-16.png、01_opening/02_part1/03_part2.png、落語ダイジェスト音声wav、出囃子イントロ、仮写真_矢島さん写真差替予定)
- 指示: CAM2/CAM4のカメラマン映り込み(21:54〜31:44/31:51)を避ける。曲名+作曲家テロップ(前回song_N.png方式、左下)、イントロ=iPhone座布団動画+出囃子、落語部分は矢島さん写真が来るまで仮写真(iPhone静止画)、最後にスタッフロール(前回の2026スタッフロール.ai流用)。
- ATEMは第二部オペラのみ(wav 2485s〜)。第一部落語(wav 0〜2485s)は無音に近い小声→ダイジェスト音声をloudnorm済wavで別作成(12箇所×38秒=456秒)。
- 曲の開始(ATEM秒)は音量の谷+映像サムネ+台本順(演奏①〜⑯)から推定。確定ではない(build.py の SONG_START)。
- PprBridge(CEPパネル)は未復元のため、prprojの直接保存はできない→XMLを本人がPremiereに取り込んで02_Premiereに保存してもらう。
- scratchpad/an/ : assets.py(PNG生成), build.py(XML生成, shake.jsonがあれば望遠の手ブレ区間を除外), kf1.raw(CAM1 1fps 160x90)。
- 2026-12-06 夕: 最終XML生成済 `02_Premiere/オペラ寄席20261204_Long_取込用_20261206.xml`(+_カット表.json)。148カット(CAM1 48/CAM2 38/CAM3 54/CAM4 8)、CAM2/4は21:49-31:56と3080s以降を回避、CAM1は手ブレ区間除外(shake.json)。全長約63.5分(イントロ21s→第一部カード4s→落語ダイジェスト456s(仮写真)→第二部カード4s→オペラ(ATEM 30s〜3325s)→スタッフロール)。`open -g -a Premiere` で開いたが取込結果は未確認(GUI確認は未実施)。
- 次: 本人がPremiereで取込→.prprojを02_Premiereへ別名保存→確認→FB。曲開始時刻のズレ・曲順はSONG_STARTで調整。矢島さん写真が届いたら仮写真を差替。
Status: waiting(本人のPremiere取込確認待ち)

## 追記 2026-12-06 11:30 個人Mac: マルチカム版Long 再依頼(新セッション)
Status: in_progress
- 依頼: ①マルチカメラシーケンスで作る(ISO 4台→マルチカム化) ②PprBridge(CEP)以外の方式=UXP「Claude Bridge」(~/Movies/TaiAI_rehearsal/Project_MidoriTea/premiere_bridge/{panel,ppb,relay.js}、UDT経由Load、Premiere 2027 Enable developer mode要)が11/24に入っている。両方使えればOK。現状 ppb status=relay:true/panelConnected:false(Premiere 2027は起動中)。
  ③イントロは短く(IMG_1496のみ、タイトル載せる程度) ④題字は「実在のロゴ」を使う(前回のPIL文字は不可): 筆文字ロゴ ai=20260913オペラ寄席東京公演/2026オペラ寄席ロゴ.ai(縦・黒・万国博覧会編)/ロゴ9月.ai(赤)。12/4用はチラシの「クリスマス特別編/オペラ寄席/美味しく召し上がれ」(ロゴai未発見→Illustratorで副題差替 or チラシから抽出)。フォント=しょかきうたげ(無料版)インストール済 ⑤第一部/第二部の中扉は不要 ⑥最後のスタッフロールはIMG_1500(7.7s,4K30p)の上にスタッフ名(進行表から: 出演5名+撮影/ヘアメイク/受付/設営等)。
- 方針: マルチカム作成API無し→ISO4本をマルチカム化は本人1操作(または新方式で可否確認)。音声は会場wav別トラック。アングルは prproj XML の SelectedTrackIndex 書換(Scripts/angles.py参照)。
- Illustrator `ai open` が120秒超でタイムアウト(起動重い)。

## 追記 2026-12-06 11:40 個人Mac: 素材準備まで完了(マルチカム組立は未着手)
Status: in_progress（次=本人がPremiere再起動+PprBridgeパネルを開く→マルチカム化→組立）
- 題字ロゴ作成済み: 02_Premiere/素材/ロゴ/オペラ寄席ロゴ_クリスマス特別編_{白,黒}_20261206.png + .ai(元=2026オペラ寄席ロゴ.ai のライブテキスト3枠を差替: 「オペラ寄席」しょかきうたげ/「美味しく召し上がれ」/〜クリスマス特別編〜、旧ロゴ層は非表示)。縦書き透過PNG 1744x4280。Dify確認で欠け無し。
- イントロ背景: 素材/イントロ・ロール/イントロ背景_IMG_1496_6.4s.mp4(1080p60,音声付)。ロール背景: 同フォルダ スタッフロール背景_IMG_1500_slow.mp4(2.5倍スロー+ブレンド、ffmpegバックグラウンド生成中 /tmp/claude-501/roll.log に ROLLDONE)。
- スタッフ名(進行表): 出演=三遊亭楽麻呂(落語)/平岡貴子(ソプラノ)/ワレンチナ・パンチェンコ(メゾソプラノ)/門田佳子(ピアノ)/大森たつし(マリンバ・パーカッション)。設営=平岡治彦、写真=矢島徹至、ビデオ=中村正樹、ヘアメイク=千木良歩美、カフェ=陶山佳子・富澤きらら、受付=富澤きらら。主催 メディカル＆アートLab表参道合同会社/協力 グループ奏・NPO法人ヘラルドの会(9月ロールの表記。チラシOCRは「オペラ酒」で要確認)/後援 落語を介して日本文化を広める会。
- PprBridge(CEP)復元済み: Scripts/adobe_cli/pprbridge、CEP拡張フォルダ、PlayerDebugMode=1(CSXS 9-12)、~/.local/bin/ppb。Premiere 2027は起動中=拡張未ロード→再起動して ウィンドウ>エクステンション>PprBridge を開く必要。UXP版は ~/Movies/TaiAI_rehearsal/Project_MidoriTea/premiere_bridge/ppb(UDTでLoad要、`env -u ELECTRON_RUN_AS_NODE`で起動)。
- 設計(次): ①ppb接続後 evalJsx で マルチカム作成APIの有無をqe/ProjectItemで確認(無ければISO4本を選択→右クリック「マルチカメラソースシーケンスを作成」を本人に依頼、同期=In点/タイムコード、音声は会場wav別トラック) ②シーケンス=イントロ(IMG_1496 6.4s+ロゴ白、短く) → 落語ダイジェスト(仮写真+音声。中扉なし) → オペラ(マルチカム、ATEM 30〜3325s、アングルはpprbridge multicamSwitch+prproj XMLのSelectedTrackIndex書換、plan=02_Premiere/…_カット表.json) → スタッフロール(ロール背景+名前カード、曲名テロップsong_NN.pngはV2) ③保存は別名prproj。Illustratorは起動済み(開いたまま)。

## 追記 2026-12-06 11:45 個人Mac: PprBridge接続トラブル
Status: waiting(本人にPremiere側のダイアログ確認依頼)
- 本人回答: スタッフロール音声=会場の拍手の続き / 協力=「グループ奏・NPO法人ヘラルドの会」(9月と同じ)。ロール背景mp4生成完了。
- PprBridge: ppb status connected:true だが、全コマンド(ping/reload含む)が応答「EvalScript error.」(ExtendScript側が応答せず)。jsxは2027用に問題なし(11/21に同版が2027で稼働)。疑い=Premiereに未処理のモーダルダイアログ(XML取込/プロジェクト選択等)またはプロジェクト未オープン。ppb.pyに応答JSON途中読みのリトライを追加済み。

## 追記 2026-12-06 12:00 個人Mac: PprBridge「EvalScript error」解消
Status: in_progress（次=マルチカム化のGUI操作の許可待ち）
- 原因: ダイアログではなく、Premiere 2027のExtendScriptに `JSON` オブジェクトが無く、dispatch/ok/fail/__reloadHost が全て例外→「EvalScript error.」。
- 対処: pprbridge.jsx 先頭に JSON簡易ポリフィル(typeof JSON==="undefined"の時のみ)を追加(リポジトリ版と~/Library/.../CEP/extensions/com.claude.pprbridge/host/ の両方)。`ppb reload` → `ppb ping` 正常(Premiere 27.0.0)。
- 現プロジェクト=roughcut/オペラ寄席20261204_Long_取込用.prproj(旧XML取込版、2シーケンス)。ExtendScript/QEにマルチカム作成APIは無し(app.project/qe.project/ProjectItemに該当メソッド無し、item.select()は有り)。UXP版はパネル未ロード。
- 次: CAM1-4を選択→メニュー「クリップ>マルチカメラソースシーケンスを作成」(System Eventsでメニュー操作可、Premiereのメニューバー取得OK)。GUI操作のため許可を取る。

## 追記 2026-12-06 12:45 個人Mac: マルチカム版Long 組立完了
Status: waiting(本人の確認待ち)
- マルチカム作成: CAM1-4をMC_ISOビンに入れ選択→System Eventsでメニュー「Clip > Create Multi-Camera Source Sequence...」→ダイアログ(名前欄にペースト+Return、同期=In Points、オーディオCamera 1)。Premiereをfrontmostにしないと効かない。ダイアログはAXで見えずスクショ(Dify経由)で確認。マルチカムseq名=MC_オペラ寄席20261204(トラック0-3=CAM1-4)。
- 組立: SSD/2026/20261204オペラ寄席動画撮影/Premiere/オペラ寄席20261204_Long_マルチカム_アングル設定_20261206.prproj、シーケンス「オペラ寄席 Long マルチカム」(約62.9分: イントロ6.4s(IMG_1496+白ロゴ+出囃子)→落語ダイジェスト456s(仮写真)→オペラ ATEM30-3325s 148カット→スタッフロール(IMG_1500スロー19.2s+名前カード))。会場wav=A1/A2、出囃子/ダイジェスト=A3/A4、曲名=V2、中扉なし。
- アングル: ppbでマルチカムを148分割配置→prprojをgunzip→VideoClipにSelectedTrackIndex/IsMulticam挿入(angles.py方式、cam-1=トラック番号)→open-project。4カメラのフレーム書き出しで構図が正しく切替わるのをDify確認済。
- 未確認/残: 通し再生での確認、曲開始時刻のズレ(SONG_START)、スタッフロール文字の見た目、仮写真(矢島さん写真に差替)。

## 追記 2026-12-06 13:00 個人Mac: 修正依頼(第2弾)
Status: in_progress
- 依頼: ①落語の音は使わない(前回同様 笑い声などで表現、尺は前回並みに短く) ②矢島さんFB写真(album set=a.29291366033845865)を保存→動画に使用 ③prprojはDropbox側(SSDではない)に全部移す。最新1つを出し、途中版は「Premiere_old/<版>/」へ ④冒頭ロゴが大きすぎ ⑤カメラ間の色温度・明るさ統一(マルチカム元で)、明るくしすぎず低コントラストは上げる ⑥スタッフロール文字はIllustratorで後から編集できる形(.ai)に。

## 追記 2026-12-06 13:30 個人Mac: 第2弾修正 ほぼ完了
Status: waiting(FB写真の取得方法待ち)
- 最新prproj=Photographer/2026/20261204寄席オペラ撮影/02_Premiere/オペラ寄席20261204_Long_マルチカム_20261206_02.prproj(Dropbox側)。旧版は同フォルダ 02_Premiere_old/<版>/(XML取込版, マルチカム_アングル前, SSD保存分)。制作スクリプト/に組立・アングル・色補正・ロールAIスクリプト。SSDのPremiereフォルダに重複キャッシュ(.prin)と取込用.xml、Auto-Saveが残存(削除は安全チェックで止まったため本人判断)。
- 色: MCソースシーケンスの4クリップにLumetri。CAM1 T-12 E+0.25 C12 / CAM2 T-92 Tint-38 E+0.4 C10 / CAM3 T-50 Tint-10 E+1.4 C6 / CAM4 T+15 E-1.1 C14。中央領域R/G≈1.25-1.30, Ymed≈72-76に揃った。
- ロゴ: Motion Scale 19%。スタッフロール: 素材/ロール/スタッフロール文字_20261206.ai(ライブテキスト+暗幕レイヤー)+PNG。
- 落語: 音声なし。素材/落語ダイジェスト/落語_笑い声_20261206.wav(42s)+仮写真6枚×7s。
- FB(矢島さん写真 set=a.29291366033845865): gmail(9227)は「このコンテンツは現在利用できません」、9230は未ログイン→本人に確認。
- 写真が入ったら: 素材/仮写真_矢島さん写真差替/ を差替→制作スクリプト/multicam_組立.py再実行→アングル→_03。
- 13:50 FBログイン完了(9230)。写真171枚を 素材/矢島さん写真_FB原本/ にDL中(fbdl.log)。次=Difyで落語(高座)写真を選別→差替→組立_03

## 追記 2026-12-06 14:10 個人Mac: 矢島さん写真取込・最新=_05
Status: waiting(本人の確認待ち)
- FB(maxakisan-bot/9230でログイン済み)から171枚DL→素材/矢島さん写真_FB原本/。Difyで落語(高座)写真を選別→6枚(原本番号3,4,36,45,49,63)を素材/落語写真_矢島さん/落語写真_1-6.jpgに。各7秒でシーケンスに配置(横長93.8%/縦長52.7%)。
- 最新prproj=02_Premiere/オペラ寄席20261204_Long_マルチカム_20261206_05.prproj。_01-04は02_Premiere_old/20261206_04_マルチカム_途中版/。
- 重要な落とし穴: Premiere 2027は複数プロジェクトを同時に開く。app.projectがどれか注意(open-project後もsaveは別プロジェクトに行った)。prproj書換後は他を全部closeDocumentしてopen -g -aで開き直す(パネルは再接続された)。ppb saveの後は数秒待ってからgunzip。
- 残: 縦長写真(6枚目)の左右黒帯(ぼかし背景なし)、Ken Burns未適用、曲名タイミングの確認、通し再生。

## 追記 2026-12-14 個人Mac: 第3弾(5カメラ化・CAM1増・音声補正・落語ズーム)
Status: in_progress
- 依頼: CAM2色補正/CAM4を左へ傾け(いずれもMC元素材で)/CAM1使用率UP/師匠声を演奏レベルへ/落語写真ケンバーンズ/オペラ冒頭(旧48;21=OP開始48.4s)の前の演技=IMG_0152を追加しMCに入れて全体再構成。
- PprBridge: 12/14時点でping正常(27.0.1)。作業用に _06.prproj(02_Premiere)を作成、_05は02_Premiere_old/20261206_05_マルチカム_FB前/へ。
- IMG_0152同期: 会場wavと相互相関で wav 2445.54s開始=ATEM −40.12s。MCは In Points同期、IMG_0152のIn=40.12。MC5_オペラ寄席20261204(トラック0-3=CAM1-4,4=IMG_0152)をGUIで作成(Window>Projectsでパネルにフォーカス+binを選択してClipメニュー、set frontmost必須、keystrokeは前面確認後)。
- 色: 全体平均では CAM2が R/G 2.0と赤強(暗部の赤が強い=彩度高く暗い)。CAM4基準。CAM4の水平は他より約+1.2°時計回り→回転 −1.0°+拡大102.5%。
- 音声: 師匠声は-50dB前後、演奏-33dB。会場wavをレベル連動で+最大16dB持ち上げ(vgain.py)→SSD 20261204_会場音声_師匠補正_20261214.wav(ATEM-45s開始)。
- CAM1手ブレ shake.json 再生成(制作スクリプト/)。カット表_5cam.json: CAM1 51%、冒頭0-30s=IMG_0152。plan5.py。
- 次: 組立_5cam→アングルXML(5cam)→色/回転/ズーム→書き出しフレーム確認→_06保存。

## 追記 2026-12-14 07:10 個人Mac: 第3弾 組立完了
Status: waiting(本人の通し確認待ち)
- 最新=02_Premiere/オペラ寄席20261204_Long_マルチカム_20261214_06.prproj(シーケンス「オペラ寄席 Long マルチカム」、MC=MC5_オペラ寄席20261204、5アングル)。_05は02_Premiere_old/20261206_05_マルチカム_FB前/。
- 構成: イントロ6.4s→落語写真6枚(ゆっくりズーム、縦長はぼかし背景)+笑い声→オペラ(ATEM 0〜3325s、冒頭0-30s=IMG_0152)→ロール。CAM1 51%/CAM2 16/CAM3 28/CAM4 3。160カット。
- 色(MC5元素材のLumetri、color5_params.json): 全カメラ RB/Tint/彩度/中間輝度を揃えた。CAM4は回転−1.0°+拡大102.5%。CAM3は暗いので露出+1.95(明るくし過ぎない)。
- 音声: 20261204_会場音声_師匠補正_20261214.wav(SSD、ATEM-45s開始、+最大16dBのレベル連動)をA1/A2に。
- 落とし穴: ①QEはアクティブシーケンスのみ(open-sequence後にaddVideoEffect) ②MC作成はWindow>Projects→bin選択→Clipメニュー、keystrokeはPremiere前面確認後(前面でないとVS Codeに入る) ③Lumetri props: Temp14/Tint15/Sat16/Exp19/Con20/Hi21/Sh22。
- 未確認: 通し再生、師匠声の聴感、冒頭の開始位置(ATEM 0にした。もっと前が必要なら要調整)、曲名の位置。

## 追記 2026-12-14 08:00 個人Mac: 第4弾(ディゾルブ・タイトルフェード・声UP・字幕)
Status: waiting(本人の通し確認待ち)
- 最新=02_Premiere/オペラ寄席20261204_Long_マルチカム_20261214_07.prproj(_06は02_Premiere_old/20261214_06_5カメラ組立直後/)。
- クロスディゾルブ167本(写真間1秒/カメラ切替0.5秒)。カット間の1フレーム隙間40箇所は前クリップを延長して解消(QE addTransitionは隙間があると付かない)。ロゴはopacity 0→100(2s)→0(終わり2s)。
- 声: vgain.py TARGET -31dB/MAXG 21 → SSD 20261204_会場音声_師匠補正_20261214_02.wav に差替(A1)。
- 字幕: mlx-whisper(scratchpad/wv venv, large-v3-turbo)で書起→音楽区間(原音-41dB以上)除外→Difyで誤変換修正→SRT 196行 素材/字幕_台詞_20261214.srt。createCaptionTrackでシーケンスに取込(書出しは「キャプションを映像に焼き込み」要)。

## 追記 2026-12-14 個人Mac: 字幕は表示しない方針に決定
Status: waiting(本人の通し確認待ち)
- 字幕確認用に 素材/字幕_台詞_確認用_20261214.txt/.md を書出し。誤認識疑い34行(「おー!」16連続・「おかしい。」4連続など)があり、本人判断で**字幕は表示しない**ことに決定(SRT修正はしない)。
- _07のキャプショントラックは未削除。書出し時は「キャプションを映像に焼き込み」をオフ/トラック非表示にする。必要なら _08 でキャプショントラックを外す。

## 追記 2026-12-14 10:50 個人Mac: _07を書出し→YouTube非公開アップロード中
Status: in_progress(アップロード完了待ち)
- 字幕: キャプショントラックは非表示のみ(削除しない、後で戻す可能性)。
- 書出し: AMEキュー(PprBridge exportVideo、プリセット=AME systempresets/4E49434B_48323634/YouTube 1080p HD.epr)。出力=SSD 20261204オペラ寄席動画撮影/書き出し/オペラ寄席20261204_Long_マルチカム_20261214_07.mp4(1920x1080、56分32秒、6.9GB、16Mbps)。
- アップロード: gmailブラウザ(9227)、既定チャンネル「写真放浪者のQuest Vlog」、非公開、タイトル=ファイル名。スクリプト=scratchpad/yt_up.py(ログ yt_up.log)。
- 落とし穴: ①playwright connect_over_cdpのset_input_filesは50MB超不可→CDP DOM.setFileInputFilesでパス直指定 ②アップロード中は#done-buttonが有効→進捗が「アップロード中」でなくなるまで待たないと中断される(1回目は中断→下書き削除済み)。
- 次: 完了後、動画URL(非公開)を本人に伝える。

## 追記 2026-12-14 11:10 個人Mac: YouTubeアップロード2回目も中断→やり直し待ち
Status: in_progress
- 書出しmp4(SSD 書き出し/…_07.mp4)は完成済み。YouTubeへは未アップロード。
- 2回目は35%で、本人がgmailブラウザ(9227)のStudioタブを操作して中断(下書き「アップロードが中断されました」が1件残存)。
- 次: 残った中断下書きを削除(scratchpad/yt_del.py)→yt_up.pyで再アップロード。アップロード中(約10分)は9227のYouTubeタブを触らない。完了表示が出る前にタブを閉じない。非公開、既定チャンネル。

## 追記 2026-12-14 11:40 個人Mac: _07をYouTubeへ非公開アップロード完了
Status: waiting(本人の確認待ち)
- 3回目で成功。動画ID=44HwB8RF7Cg(非公開、既定チャンネル「写真放浪者のQuest Vlog」)。URL=https://youtu.be/44HwB8RF7Cg 、Studio=https://studio.youtube.com/video/44HwB8RF7Cg/edit 。アップロード後にHD処理中(残り数分)。
- 2回目の中断は本人の誤操作。中断下書きは削除済み。

## 追記 2026-12-15 個人Mac: FB本文が見つからず確認待ち
Status: waiting(本人にFB内容を確認)
- 依頼: YouTube確認のFBに対応→3分版・1分版も作る。
- 探した場所: work_status全文、Daily/ClaudeLog、直近のセッション履歴、YouTube Studioのコメント欄(gmail、コメント0件)、Teams/Outlook export(12/14以降のオペラ寄席関連なし)。FB本文はどこにも残っていない。
- 次: 本人からFB内容を受け取る→Longを_08で修正→3分版/1分版(10月の東京版Long/3min/1minの作り方を踏襲)。

## 追記 2026-12-15 個人Mac: 3分版・1分版を作成(盛り上がり中心)
Status: waiting(本人の確認待ち)
- 方針: Longは今のまま。FBはまだ無し。Long書出しmp4(_07)からffmpegで切出し(Premiere prprojは作っていない)。スクリプト=scratchpad/mk.py(clip表を編集して再実行)。
- 出力(SSD 書き出し/): オペラ寄席20261204_3min_20261215.mp4(2:55)、_1min_20261215.mp4(0:59)。1080p30、クロスフェード0.6s、最後2秒フェードアウト。
- 構成: タイトル→各曲の盛り上がり(音量最大区間)→くるみ割り人形メドレー→カーテンコール(花束、空舞台前で終了)。シーケンス時刻=ATEM+48.4s。
- 注意: Long _07 mp4には字幕が焼き込まれている(1:00付近で確認)。字幕非表示の意図なら _08 で要再書出し。3分/1分は演奏区間のみのため字幕なし。

## 追記 2026-12-15 個人Mac: 3分/1分のPremiereプロジェクト作成
Status: waiting(本人の確認・手直し待ち)
- 最新(3分/1分用)=02_Premiere/オペラ寄席20261204_3分1分_20261215.prproj(_07のコピー。Longシーケンスも同梱)。シーケンス「オペラ寄席 3分」(2:61≒3:01)「オペラ寄席 1分」(1:03)。
- 構成: Longシーケンスをネスト(place-range)で区間ごとに並べ、境目にCross Dissolve(30f=約0.5s)、音声Constant Power、最後はDip to Black/音2秒フェード。手直しはネストをダブルクリックでマルチカム/カットを編集。
- 区間表はscratchpad/mk.py相当(3分: 0-7,445,550,843,1286,1743,2242,2491,2911,3221(30s),3350 各16s)。mp4(ffmpeg版)は別途SSD書き出しにあり。
- 落とし穴: place-rangeの--atは前クリップのendを使う(秒の丸めで1フレーム隙間→ディゾルブ不可)。QE addTransition(d,true,"00:00:00:30")。

## 追記 2026-12-15 個人Mac: 白飛び対応・3分再構成・1分を予告編化
Status: waiting(本人の確認待ち)
- 白飛び: Long上のアングルで顔が白飛びしていたのは猫の二重唱(Long 1286〜1298s、肌の白飛び約4%)。この区間は不使用に。他は数値上OK(補正エフェクトは未適用)。
- 重要な誤り訂正: Long 3204s以降はカーテンコール(拍手・花束)。メドレー演奏は〜3200s。旧mp4(ffmpeg版3min/1min)の「3221/3226」は拍手区間だった→旧mp4は古い(未更新)。
- prproj(02_Premiere/オペラ寄席20261204_3分1分_20261215.prproj): 「オペラ寄席 3分」=約3:01(1433の区間に差替、終盤=メドレー3084/3176+カーテンコール3204)。「オペラ寄席 1分」(旧ダイジェスト)は残置。新規「オペラ寄席 1分 予告編」(約61s)=ピアノ静かな導入(978〜)+白文字カード「2026.12.4霞町の夜/歌と、/ピアノと、/マリンバと、/そして、落語。/年の瀬の音楽会、開演。」→無音1s→メドレー(3176〜)→カーテンコール→ロゴ+「霞町音楽堂 2026.12.4」。カードPNG=素材/予告編テキスト/。
- 落とし穴: QE(trl.py等)はアクティブシーケンスに適用→必ずopen-sequenceしてから。曲名ロワーサードがLongに焼き込み(曲頭〜約10秒)→曲頭を避ける。
