# GBCバンド新曲 楽譜化（Beautiful Mess / First Wind）

## 2026-10-08T14:20+09:00
Status: done
What: 2曲のmp3を自動採譜し、リードシート（ボーカルメロディ＋コードネーム＋ベース）をPDF/MusicXML/MIDI/.lyで `Photographer/2026/20261008GBCバンド新曲/楽譜/` に保存。パイプラインは ~/MusicTranscribe（詳細は memory music_transcription_pipeline）。
Next: ユーザー確認後、必要ならギター/キー/ドラム譜追加やコード・メロディの手直し。

## 2026-10-08T15:45+09:00
Status: done
What: v2作成。ギター/キーボード/ドラム追加、バンドスコア＋パート譜5種＋全パート確認用MIDI＋MusicXML(_20261008付きで 楽譜/ に保存)。精度改善: beat_thisでビート同期グリッド(旧版はテンポ推定ずれで後半ズレ)、CREPEでボーカル/ベースのf0、6ステム分離、打点特徴でドラム判別、HMMコード推定。
Next: 外部Webサービス(Klangio等)へのアップロード可否をユーザーに確認中。

## 2026-10-08T17:30+09:00
Status: done
What: 外部3サービス(Klangio/Songscription/Moises)をmaxakisan専用ブラウザ(port 9230)でサビ30秒比較→Klangioが最良だが全曲・DLは有料(1曲¥299)、ユーザーは課金しない判断。比較結果を取り込みv3作成(_20261008_01): ギターをコード×ギターオンセットのパワーコード8分刻み+TAB、ハイハット8分を小節単位判定、原曲と実時間同期の確認用MIDI(pretty_midi、拍位置そのまま)、テンポ表記を平均IBIで128.6/144.5に修正、ベースの空白をbasic-pitchで補完。
Next: ユーザーの試聴フィードバック待ち。

## 2026-10-08T17:45+09:00
Status: done
What: 確認用MIDIのミックス調整(ドラムが大きすぎるとの指摘)。CC7音量 Vo110/Ba100/Gt72/Dr70/Key62/Pad45、ドラムのベロシティ キック85/スネア78/ハイハット42、パン Gt左/Key右。_20261008_02.mid として保存。
Next: 試聴フィードバック待ち。

## 2026-10-08T17:50+09:00
Status: done (paused)
What: ユーザーがプロジェクトメンバーに確認するため、このチャットはいったん終了。最新の納品物: 楽譜/ の `_20261008_01`(スコア・パート譜・MusicXML・ly) と `_20261008_02.mid`(バランス調整版の確認用MIDI)。
Next: メンバーのフィードバック(曲名・小節・パート単位)を受けて修正。作業環境は ~/MusicTranscribe(v4_*.py)、手順は memory music_transcription_pipeline。

## 2026-10-08T18:00+09:00
Status: done (paused)
What: 「Klangioの結果をどう全体に反映したか・精度は上がったか」の質問に回答。Klangioのファイルは取り込んでいない(DL不可)。参考にしたのは書き方の方針(ギター)とコード・テンポの答え合わせのみで、精度の定量評価はしていない、と説明。
Next: 希望があればKlangio無料20秒との小節単位比較で部分的な精度検証。

## 2026-10-27T10:20+09:00
Status: done (返信は未投稿・本人確認待ち)
What: Teams「バンドやろうぜ」で木村さんから依頼(10/26)の「Keep it Rolling2.mp3」をTeams添付(SharePoint, CDP 9226のctx.requestで?download=1)から取得し、既存パイプラインをコピー(~/MusicTranscribe/k_*.py)して採譜。Eb major/約167BPM(beat_thisが83↔167で揺れるが make_grid が補間)/157小節。出力は `Photographer/2026/20261027GBCバンド候補曲_KeepItRolling2/楽譜/`(バンドスコア・パート譜5種・MusicXML・ly・確認用MIDI(ミックス適用済み)、末尾_20261027)。lilypond出力名が `-Score.pdf` のように曲名が抜けるので手でリネームした。
Next: 田辺さん依頼の「PDF/MIDI→音を鳴らして原曲と比較する」検証フローは未着手(確認用MIDIは作成済み)。Teams返信は本人確認後に投稿。

## 2026-10-27T10:50+09:00
Status: done (paused)
What: Keep it Rolling2の精度確認(コード一致0.415でBM0.422/FW0.412と同程度、ドラム再現率0.68/正確さ0.94、スケール外音は声5.2%/ベース5.4%)。田辺さんへ渡すMIDI3本(KIR2 _20261027、FW/BM _20261008_02)を案内。Teams返信・MIDI投稿は本人が実施予定(未投稿)。ユーザーはメンバーの反応待ちでチャット終了。
Next: 反応が来たら ~/MusicTranscribe の k_*.py(KIR2用コピー)と *_v4.pkl を編集して再生成。田辺さんの「PDF/MIDIを鳴らして原曲比較」検証とBeautiful Mess修正は未着手。

## 2026-11-15T10:30+09:00
Status: done (実音源での検証待ち)
What: クレーム(採譜の品質が低く使えない)を受け、個人Macで採譜パイプラインをv5として再構築(Dropbox/Program/MusicTranscribe2)。正解付き合成曲での評価ハーネスを新設し、ドラム同時打・3連・同音連打・休符/小節数・記譜(ナチュラル乱発)を改善。合成曲でのF1は memory music_transcription_v5_rebuild。
Next: クレーム対象の実音源(mp3)を受け取り、同じ評価観点(コード・メロディ・リズムの誤り箇所)で実曲検証。beat_thisサーバ復旧後に再確認。

## 2026-11-15T12:00+09:00
Status: done (ユーザー試聴待ち)
What: 3曲(BM/FW/KIR2)をv5で再採譜し `楽譜_v5_20261115_01/` に保存(MusicXML/バンドスコアPDF/確認用MIDI)。compare_real.pyで旧版と同基準比較(詳細は memory music_transcription_v5_rebuild)。ドラム過検出・ベースのオクターブ・KIR2の半分テンポを修正。
Next: ユーザーが楽譜/MIDIを確認 → 指摘箇所(曲・小節・パート)を直す。ドラム適合率・ボーカル精度の改善余地あり。

## 2026-11-15T午後
Status: done (ユーザー試聴待ち)
What: v5を聴いて「まだ違う」との指摘(具体箇所なし)。v6=演奏用整理を追加(Program/MusicTranscribe2/mt/arrange.py, transcribe.py に統合, --raw で無効)。コードを半小節に多数決で揃え、ギター=検出ストラム位置の代表パターン化+パワーコード、キーボード=持続トライアド、ドラム=小節パターンのクラスタ化、ベース=コード構成音/調内へ補正、ボーカル=孤立外れ音補正。出力 `楽譜_v6_20261115/`。compare_realではv5と同等(chroma -0.005〜-0.015、他ほぼ同じ)=数値上の改善なし、譜面の読みやすさ改善が目的。beat_thisは依然DL不可(cloud.cp.jku.at 500, HF 401)。
Next: ユーザーが「どこがどう違うか」(曲・小節・パート・聞こえ方)を返す→そこを直す。ボーカル音高0.69-0.82・ドラム適合0.63-0.79が客観的な弱点。

## 2026-11-15T夕
Status: done (ユーザー試聴待ち)
What: ユーザー指摘「MIDIの音量が一定すぎ/ドラムに不要な音符/音楽は同じ小節が続く。作曲の作り方を学んで」。Web調査(4小節フレーズ・8/16小節セクション、フィルは最終小節後半、スネア2・4拍最強・ハット拍頭>裏・ゴースト弱、ギターはセクションで同パターン、ベース=根音+キック)を反映し v6.1: arrange.py に phrase_groups(4小節フレーズ+同コード進行クラス)/consensus_drums(クラス内多数決で一定グルーヴ+最終小節後半のみフィル)/consensus_guitar/bar_dynamics(ステム音量→小節ごとの強弱)。score.build_midi を強弱付きに(ベロシティ=楽器別基準×セクション音量+拍アクセント、ドラムは定型ベロシティ、CC11)。出力 `楽譜_v6_20261115_01/`。ドラム適合率 FW .79→.81, KIR2 .63→.66、MIDI本数: ドラム1296→1170、ベロシティ幅 Vocal58-106/Gt56-99/Dr38-116(v5は固定値)。
Next: ユーザー試聴→指摘反映。未実装: セクション名(A/B/サビ)表示、クラッシュ、ベースのリズム多数決、パート別PDF。

## 2026-11-15夜
Status: done (ユーザー試聴待ち)
What: BM確認用MIDIでEl.Guitが大きすぎるとの指摘。mt/balance.py 新設: 原曲ステムのRMSと、MIDIをパート別にfluidsynth CLI(CC7/CC11反映)で音にしたRMSを比べ、CC7を3回反復補正(検証で原曲との差0.1dB以内)。transcribe.pyに統合(arrangeモードで自動)。出力 `楽譜_v6_20261115_02/`。※pretty_midi.fluidsynth はCCを無視するのでバランス測定に使えない。繰り返し整理は好評。
Next: 試聴→指摘反映。

## 2026-11-15深夜
Status: done (ユーザー試聴待ち)
What: 「Vocal/Drumの音符が変なタイミングで入っている」指摘(「6分割」は16分格子と解釈)。診断=librosa拍が実音より遅れ(ドラムが16分格子から-35ms、71-82%が30ms超ずれ)+拍が最大0.2-0.5秒ふらつく。対策: beats.refine_with_onsets(ドラム/ベース/ボーカルの発音が16分格子に乗るよう拍を円平均で補正、±4拍窓×4反復)を transcribe に統合、整理モードは3連を出さず16分格子のみ。結果: ドラムの30ms超ずれ 71-82%→0-6%、MIDI打点は実際の立ち上がりとほぼ一致(旧版は約30ms遅れ)。出力 `楽譜_v6_20261115_03/`。注意: compare_real.pyのドラム適合/再現は参照オンセット(librosa onset_detect)が約35ms遅れる偏りがあり、補正後に下がって見えるが実際は改善。ボーカル/ベースは16分格子から中央20-30msずれが残る(声・ベースの人間的な揺れ)。
Next: 試聴→指摘。3連・シンコペが多い曲で16分固定が合わない場合は --raw系/3連再有効化を検討。

## 2026-11-15T17:10+09:00
Status: waiting (ユーザー判断待ち: モデル導入の許可 / SUNOステムの入手可否)
What: v6_03を原曲と聞き比べ「全然違う」。方式を根本から再検討(v7方針)。判明: (1)現行は全パート手作りDSP(帯域フラックス/テンプレ照合/CREPE+規則)で学習済み採譜モデル未使用。拍もbeat_this不可でlibrosa代替=土台が弱い。(2)3曲はSUNO製(Teams 10/26田辺さん)。SUNOはPro=最大12ステムWAV、Premier(Studio)=ステム→MIDI書き出しが可能らしい(要公式確認)。(3)田辺さん10/30: 有効なのはコード進行。課題はキーボード譜。Vo/Dr/Gt/Baは各自耳コピ方針。候補モデル: 拍=beat_this(公式DL 500継続、HFに非公式ミラー有)、コード=BTC(ISMIR19, 重み同梱)、ドラム=ADTOF-pytorch(重み同梱)、全パート=YourMT3+(HF space)、歌=ROSVOT/SOME。~/MusicTranscribe/ext に BTC-ISMIR19 と ADTOF-pytorch を clone 済み(未インストール・未実行)。pip install と非公式ミラーからの重みDLは auto mode の権限でブロックされ未実施。
Next: ユーザーの回答後 → (A)SUNOステム/MIDIが取れるならそれを入力に。(B)許可が出たら BTC/ADTOF/beat_this/YourMT3+ を導入し、BMで現行と聞き比べ用の音源(原曲ステム+採譜音)を作って比較。成果物の主軸は「小節ごとのコード進行表+構成」に置く。

## 2026-11-15T18:00+09:00
Status: done (ユーザー試聴待ち)
What: 許可を受けモデル導入(SUNOステムは取得不可と回答あり)。~/MusicTranscribe: beat_this重み(models/final0_a.ckpt, HFミラー2か所でSHA一致)、ext/BTC-ISMIR19(numpy2/yaml修正済)、ext/ADTOF-pytorch(venvにeditable install)、ext/YourMT3+(専用venv ext/ymt3venv, CPU 2分/曲)。BMで比較: YourMT3+は歌.60(旧.74)・ベース未検出で不採用、ADTOFドラムは適合.79/再現.94(旧.67/.73)で採用、BTCコードは旧と概ね一致(D-C-G-D)。transcribe.py に統合(mt/models.py; --legacy で旧方式)。BM v7 のcompare_real: chroma .903、歌.74/.76、ベース.82/.90、ドラム適合.72/再現.89。出力 `楽譜_v7_20261115/`(3曲+`聞き比べ/`にBMのパート別 左=原曲/右=採譜wav, ab_listen.py)。
Next: ユーザーが聞き比べで「どのパート・どの小節が違うか」を指摘 → 修正。歌・ベース・鍵盤・ギターは旧DSPのまま(モデル置換で改善せず)。コード進行表の別出力は未作成。

## 2026-11-15T18:40+09:00
Status: done (ユーザー試聴待ち)
What: 聞き比べ(左=原曲ステム/右=採譜)への指摘4点を反映し v7.1。(1)Guitar差大→繰り返しパターン寄せをやめ、ギターステムの実発音位置(8分格子)+BTCコードのトライアド、鳴っていない小節は書かない(A.strum_guitar/bar_active)。(2)Drum「一つに揃えている」→consensus_drums廃止、ADTOF検出をそのまま、タム/シンバルを別楽器に(tom=45, cy=49)。(3)Keys無いはずの音→原因=ギターが鳴る全小節に和音を生成していた。pianoステムはほぼ無音(-85dB)で、鳴っている小節のみに限定(BM 26/131, FW 12/97, KIR2 6/158小節)。(4)Vocal歌っていない所の音→歌の上位から-20dB未満のノートを除去(P.gate_quiet)、1音が2音に割れる→±1半音で片方短い/同音で音量の谷なしを結合(P.merge_split)。BM 294→190, FW 307→224, KIR2 427→306音。聞き比べの音色をMS Basic.sf3(実楽器に近い)に変更。出力 `楽譜_v7_20261115_01/`(3曲+聞き比べ15本)。数値比較(compare_real)は未実施。
Next: 試聴→指摘。ギターはコード当てはめ(実音高ではない)なのでリフ/単音フレーズは再現されない点が残課題。

## 2026-11-15T23:20+09:00
Status: waiting (ユーザー判断待ち: GAME実行許可 / MuScriptorのHFライセンス同意 / BM後半は歌なしで正しいか)
What: v7.1「全然良くならない」→ 採譜方法を調べ直し。(1)調査: 全自動バンド採譜は最良の商用でも楽譜F1 0.3〜0.5(Klangio自社ベンチ Rock band 0.36)。新モデル MuScriptor(2026-07, HFライセンス同意が必要)、BS-RoFormer SW(6ステム分離)、GAME(歌→音符)。(2)診断(BM): 歌は正しい音76%・半音ずれ11%・抜け8%、ベースはオクターブ誤り8%。BMは2:00以降インスト。(3)BS-RoFormer SW を ext/sepvenv に導入しBMで実行(2分37秒)。旧Demucsの漏れ(歌2:20/3:20、3:00-3:40の偽ギター、ピアノを全曲無音と誤判定)が原因と特定。(4)GAME を ext/GAME・ext/gamevenv・models/game に導入したが、実行は auto mode が2回ブロック。詳細は memory music_transcription_v8_research。診断スクリプトは Program/MusicTranscribe2/diag/。成果物(楽譜)は今回は未作成。
Next: 許可不要で進められる順 → ①FW・KIR2も BS-RoFormer SW で分離 ②mt/separate.py を新分離に差し替え、新ステムで歌f0を取り直して diag_vocal.py で再採点 ③コード進行表+構成の単独PDF ④新ステムで聞き比べ音源を作り直し。許可後 → GAME(歌)、MuScriptor(ギター/鍵盤/その他)。出力先は `楽譜_v8_YYYYMMDD/`。

## 2026-11-15T23:30+09:00
Status: in_progress (v8 実装中)
What: ユーザー回答=GAME実行許可 / MuScriptorはライセンス同意する(HFの muscriptor-large・medium のページをブラウザで開いた。同意後に `hf auth login` が必要、hf CLI は `~/MusicTranscribe/ext/ymt3venv/bin/hf` のみ) / BM 2:00以降は歌なしで正しい。①FW・KIR2 を BS-RoFormer SW で分離済み(`work/<曲>/sep/bs_sw/`)。GAME を3曲の新歌ステムで実行済み(`~/MusicTranscribe/v8/game/{BM,FW,KIR2}/*.csv`、1曲1.5分)。新ステムのf0は `work/<曲>/{vocal,bass}_f0_sw.npz`(v8/f0_all.sh)。BM歌の再採点(新ステムf0基準): v7.1 正しい71%・抜け11%・無音部の音符3.1秒 / 新ステム+従来法 78%・抜け5%・無音部0秒 / 新ステム+GAME 73%(ただし疑似正解のCREPE f0がサビのハモリ区間でオクターブ誤りを起こしており、GAMEの「誤り」25音のうち約9音は正解側の誤り。GAMEはハモリ区間でも音符を出せる)→ 歌はGAMEを採用。コード変更: `mt/separate.py`(sw既定)、`mt/models.py`(game_csv/game_notes, adtof tag)、`mt/chordchart.py`(新規: コード進行表+構成PDF, matplotlib)、`v8/score_vocal.py`・`v8/f0_sw.py`。
Next: transcribe.py を v8 化(--sep sw, 歌=GAME, 状態を work/v8_state.pkl に保存, コード進行表PDF出力) → 3曲実行 → `楽譜_v8_20261115/` → 聞き比べ音源(ab_listen.py を新ステム対応) → MuScriptor(同意後)。

## 2026-11-16T00:10+09:00
Status: waiting (ユーザー作業・判断待ち: MuScriptorのHFライセンス同意+`hf auth login` / 聞き比べの感想 / 歌は2方式のどちらが近いか)
What: v8 を3曲に適用し `楽譜_v8_20261115/` に出力(コード進行表+構成PDF・バンドスコア・MusicXML・確認用MIDI・聞き比べ15本+歌の別方式3本)。新分離(BS-RoFormer SW)・歌=GAME・コード進行表(mt/chordchart.py)を transcribe.py に統合。歌の採点はGAMEが従来法を上回らず(BM 68.8 vs v7.1 71.1、KIR2 74.0 vs 79.1)、確実な改善は無音部の音符ゼロのみ。詳細は memory music_transcription_v8_research の「v8 実装結果」。
Next: ①ユーザーがHFで muscriptor-large/medium に同意 → `~/MusicTranscribe/ext/ymt3venv/bin/hf auth login` → `pip install muscriptor`(専用venv)でギター/鍵盤/その他を採譜。②聞き比べの指摘(曲・パート・時刻)と歌の方式選択を反映。③コード進行表の「?」小節と構成の区切りを本人/バンドの耳で確認してもらい修正。

## 2026-11-16T06:05+09:00 (個人Mac) Status: in_progress
- 本人: HF同意完了。聞き比べの感想 = Guitarが最悪(最初から合わない)、Keysもあまり合わない、Drums/Bass/Vocalは前回と変わらず。
- 確認: `hf auth whoami`=ログイン済、muscriptor-large/medium アクセス可(smallは未同意、不要)。
- 原因特定: v8のGuitar/Keysは採譜ではなく「推定コードから生成したストローク/伴奏」(transcribe.py の strum_guitar / gen_keys)。BM冒頭はBTCがC、実ギターはD3単音の8分刻み → 最初から不一致。
- 対応中(v8.1): MuScriptor 0.4.0 を `~/MusicTranscribe/ext/musvenv`(py3.12, uv)に導入。`muscriptor transcribe <stem.wav> -m large --detect-tempo false -o out.mid`。medium は1ステム57秒。
- 一括実行: `~/MusicTranscribe/v8/mus_all.sh`(3曲×guitar/piano/other/mix、large)。進捗 `~/MusicTranscribe/v8/mus/progress.log`。
- コード: `mt/models.py` に mus_midi/mus_notes、`transcribe.py` に `--poly {mus,gen}`(既定mus。旧版 `transcribe_v8_bak_20261116.py`)、`v8/score_poly.py`(ステムCQTとの照合採点)。
- 試算(BMギター): 最強音を含む割合 v8 59.1% → MuScriptor medium 89.7%、空白 28.0% → 0.4%。ただし無音部の音符 0.1s → 9.5s(小節単位の無音ゲートで落とす予定)。

## 2026-11-16T06:55+09:00 (個人Mac) Status: waiting(本人の聞き比べ待ち)
- v8.1 完成: ギター/鍵盤を MuScriptor large の採譜に置換。出力 `Photographer/2026/20261008GBCバンド新曲/楽譜_v8_20261116/`(3曲×PDF2+xml+mid、`聞き比べ/` に Guitar/Keys 6本のみ。Vocal/Bass/Drumsは変更なしなので v8_20261115 のものを参照)。
- 採点(ステムCQT照合, 最強音を含む割合): BM Guitar 59→80 / Keys 29→56、FW Guitar 75→71(支持率49→60) / Keys 14→75、KIR2 Guitar 57→71 / Keys 4.5→18(空白75%)。KIR2 Keysは piano ステムの鳴っている小節が10/158のみ。
- KIR2 の mix 採譜(large)は未完了のまま走行中/または完了(progress.log参照)。mixは突き合わせ用で未使用。
- 待ち: 聞き比べの感想(Guitar/Keys)。

## 2026-11-16T07:10+09:00 (個人Mac) Status: in_progress
- 本人評価: v8.1(ギター/鍵盤=MuScriptor large)は「大きく改善」。→ 既定採用で確定。
- 次の候補: KIR2 Keysの空白(piano鳴動判定10/158)、medium/large比較、ドラムDrumSep確認、歌詞(Whisper)、FWの歌セクション分割。

## 2026-11-16T08:05+09:00 (個人Mac) Status: waiting(本人の聞き比べ・歌詞確認待ち)
- 本人不在で①〜④を自走。出力 `Photographer/2026/20261008GBCバンド新曲/楽譜_v8_20261116_01/`(3曲: バンドスコアPDF/コード進行表PDF/MusicXML/確認用MIDI + `聞き比べ/`Guitar・Keys 6本 + `<曲>_歌詞下書き_20261116_01.txt` 3本)。
- ①KIR2 Keys: 原因=MuScriptorをlargeで全曲通しにすると鳴っているotherステムが0音符になる(KIR2 other 20〜140秒)。mediumは同じ区間を拾う。全9ステムで large/medium を採点→ **guitar=medium / other=medium / piano=large**(`mt/models.py MUS_MODEL`)。KIR2 Keys 最強音一致 18→63%、BM Keys 56→61、FW Guitar 71→79。30秒分割版 `v8/mus_seg.py` も用意(large分割も良好)。MuScriptorは無音ステムにも幻の音符を出すので小節の鳴動判定ゲート必須。
- ②ドラム: DrumSep(`v8/drumsep/BM/`)とADTOFの打点一致 kick 87-98% / snare 80-84% / hh 75-86% → 現行ADTOFで問題小、変更なし。DrumSepはrideを310打点検出、ADTOFはride無し(hhに混ざる可能性)。未対応。
- ③歌詞: `ext/whispervenv`(mlx-whisper, large-v3-turbo)。**BMは英語、FW/KIR2は日本語の歌**。幻の文(Thank you/ご視聴/作詞…初音ミク/OBJ)を除去して下書きtxt化。聞き間違いあり(例:「射された空の子」)→本人の正しい歌詞待ち→MusicXMLへ歌詞を載せる。
- ④FWのセクション: `chordchart.repeat_edges` で、歌ありの24小節以上の区間をコード進行の繰り返しで割る。FW: A10-37/B38-57(サビ相当)。BM/KIR2は区切りが細かくなりすぎないよう限定(KIR2は区間が増えた: D/E/F/G…、要確認)。旧版 `mt/chordchart_bak_20261116.py`。
- 未着手: GAMEを日本語(-l ja)で再実行(FW/KIR2は日本語曲なのにen指定だった)、ride、large分割の採用検討。
