# BX塾 講義動画・資料の英語化（20261216資料英語化）
Status: in_progress

- 依頼(2026-12-16): `Work/GBC_戦略企画部/GBC_BX/20261216資料英語化/` の動画2本(共有/、094457=2h16m、125832=70m)に英語字幕を付け、映っているスライドを英訳版に差し替える。スライド英訳は資料翻訳ツールを使う。本人は外出中、質問はTeams [WAIT]、それ以外は仮決めで進める。
- 作業場所: `~/Movies/BX_EN_20261216/`（v1=094457、v2=125832、pdf/、tool/、log/）。納品は元フォルダへ別名保存、元ファイルは触らない。
- 動画は会場スクリーンをカメラで撮ったもの(人物が前に立つ)。位置はほぼ固定(左上,右上,右下,左下): v1+1-2資料 [124,77][1216,83][1243,774][72,775] / v1+1-3資料 [345,143][1221,153][1239,703][313,701] / v2+1-4資料 [172,188][1080,204][1103,762][137,778]。match.py(SIFT)でページと位置を判定。
- 対応資料: v1 約540-2200秒=1-2、約2820-8160秒=1-3 / v2 0-約3500秒=1-4、以後は休憩と#5講義のタイトル(PDFなし)。
- 英訳: tool/sess.js(翻訳ツールv0.8をヘッドレス常駐、edit_N.json を置くと en_N.pdf を再生成) + refine.py(ページ単位でDify校正)。1-2とアジェンダは校正済み。
- 文字起こし: ja.json(turbo)済み、ja_l3.json(large-v3)実行中 → 2つとスライド文を突き合わせて補正・英訳する。
- 未確認: 弓田拓也のローマ字(Takuya Yumita は確度低)。
- 次: 1-3/1-4の校正 → 字幕SRT → 合成(台形補正+人物切り抜き) → QA → 納品・Teams [DONE]。
- 10:30頃 追記: 1-2/1-3/アジェンダの英訳PDFは tool/s_*/en_1.pdf。1-4は refine.py d14 実行中→ en_1.pdf 待ち。en_1(1-2)のp16はSTEP 1〜3ラベルが本文と重なる→要修正。「On the Day/Day Of/Day」の表記ゆれも統一する。
- スライド区間: v2/segm.txt(完了、約3536秒まで特定済み)、v1/segm.txt(実行中)。形式=開始 終了 [(時刻, 一致点数, 資料, ページ, 次点…)]。一致点数が低い区間は要目視。
- v1の約4320-5340秒に配布PDFに無いスライド(「価値創造セッション ご支援内容」等、クライアント事例)が映る → フレームを台形補正して画像として英訳する。納品時に本人へ「配布PDFに無いページが映っている」と伝える。
- 人物切り抜き: Apple Vision(segtest.py、品質1、1コマ約19ms)で良好。カメラ映像の範囲は x<1675, y 70-1010(切り抜きもこの幅で行う。1400で切ると人物が途切れる)。下の黒帯 y>1010 と名前タイル(左下)があり、字幕は下帯付近に置く。
- 合成方針: PowerPoint編集画面の区間は、スライド部分に英語版を同位置で重ね(指差しとずれないため)、左のサムネイル・リボン等の日本語UIは無地で覆う。明るさはスクリーンの実写に合わせる。出力16fps、音声は元のまま。
- 10:50頃: 英訳PDF4本(tool/s_d12,d13,d14,agenda の en_1.pdf)は校正再生成まで完了。スライド特定: v1/ncc.txt, v2/ncc.txt(台形補正+相関、1秒刻み。値0.6以上が確定、0.15未満は配布PDFに無い画面)。v1の未特定区間=約2169-2775秒(PPT編集画面)、約4290-5310秒(クライアント事例等)→画像として個別に英訳。ja_l3.json(large-v3)は実行中。次=字幕(ja→en、SRT)、合成プログラム(comp.py)の作成・短区間テスト。
- 本人に聞く事項(未確認、仮決めで進行): 弓田拓也のローマ字(Takuya Yumita、確度低)。
- 10:35 追記(コンテキスト圧縮に備えた引き継ぎ):
  * 合成の試作成功(test/*.mp4)。render.py(v t0 t1 out.mp4 [subs.json]) = 台形補正+光量合わせ+Vision人物切り抜き+字幕。plan2.json(区間・H・フレーム精度の切替時刻)、bounds.py/plan.py/ncc.py/match2.py は作成済み。出力は out/、chunkに分けて並列実行→concat→元音声をmux。
  * スライドが映らない区間(白紙スクリーン)=v1の0-475,2169-2799秒 / v2の3560-3880秒 → 置換不要。
  * 配布PDFに無いスライド: v1の4291-5311秒(日本生命/価値創造セッション/SUZUKI/AI活用PJ等、PPT編集画面、約17分)と v2の約4100-4204秒(「BP/BX塾 #5 BX領域開発の実践プロセスとKSF」タイトル1枚)。翻訳ツールは画像のみPDFを受け付けない(テスト済み)ため、台形補正した写真→Vision OCRで行位置→DifyでJa/En→inpaint+英文描画、の別手順で対応する(未実装)。品質は参考扱いなので納品時に本人へ「元PPTXがあれば差し替え可」と伝える。
  * 字幕: subs.py(v 入力json名 出力名)。文字起こし v1/ja_l3.json 完了、v2は turbo(ja.json)で作成済み(v2/subs_turbo.*)。large-v3(v2)は実行中。ASR誤りが多いのでLLMが文脈補正して英訳。「ご視聴ありがとうございました」等の幻聴は除外する。
  * 英訳PDFの最新版: tool/s_d12/en_2.pdf(見出し統一済み), s_d13/en_1.pdf, s_d14/en_1.pdf, s_agenda/en_1.pdf。assets/en,ja に1600px画像化済み。表のセル幅が狭く英文がはみ出す箇所が一部ある(要:最終確認、必要なら短縮版を再生成)。
  * 次: v1/v2字幕 → 全チャンク並列レンダ(除: 未知スライド区間)→未知スライド処理→再レンダ→concat/mux→QA→納品(元フォルダに別名保存: 動画 _EN_20261216.mp4 + .srt + 英訳PDF4本)→Teams [DONE]。

## 2026-12-16 12:35 会社Macでやり直し(個人Mac停止のため) — Status: in_progress
- 個人Macのローカル作業(~/Movies/BX_EN_20261216)は引き継げず、**全て案件フォルダ内** `Work/GBC_戦略企画部/GBC_BX/20261216資料英語化/作業/` で再構築(本人指示: 作業はDropbox内のみ、[[feedback_work_inside_dropbox_only]])。引き継ぎ時はこのフォルダの tool/ と各 json を見る。
- 環境: ffmpegは .venv の imageio_ffmpeg(PATHに無い→mlx_whisper用にscratchpad/binへsymlink)、mlx-whisper・pyobjc-Vision を .venv に追加。
- tool/translate_pdf.py(PyMuPDF+dify_llm、ja→en、キャッシュ=*_en.json) → pdf/{d12,d13,d14,agenda}_en.pdf 生成済み(表の端で少し重なる箇所あり、要改善)。
- tool/ncc.py: 2秒間隔フレーム(v?/f/)を台形補正→PDF各ページとNCC → v?/ncc.json。tool/plan.py → v?/plan.json(置換区間 v1=5494秒/v2=3400秒)。
- tool/seg.py(Vision人物マスク)、tool/render.py(v t0 t1 out.mp4 [subs.json]: 差替+光量合わせ+字幕焼込)。6秒試験OK(位置・人物OK、文字の窮屈さのみ課題)。
- 文字起こし: asr.py(mlx-whisper large-v3)実行中 → v?/ja_l3.json。次=字幕ja→en(LLM補正)→チャンク並列レンダ→concat+音声mux→納品。
- 12:50 自動パイプライン tool/run_all.sh を起動(作業/ で実行、ログ log/run_all.log)。asr.py(文字起こし)完了待ち→tool/subs.py(字幕英訳)→render.py をチャンク(600秒)6並列→out/v?_EN.mp4(音声mux)。ASRは約40〜60分、レンダ約1時間の見込み。完了後: QA(フレーム数枚をDifyで確認、字幕・音声)→元フォルダ共有/へ別名保存(_EN_20261216.mp4 + .srt + 英訳PDF4本)→Teams [DONE]。未置換区間(PPT編集画面・事例スライド)があることを本人に伝える。asr.py/run_all.sh が止まっていたら再実行(生成済みはスキップされる)。

## 2026-12-16 12:40 進捗確認 — Status: in_progress
- run_all.sh(12:35起動)は ASR(asr.py、12:28起動)待ち。v1 約23%(文字起こし毎秒約400フレーム)。ja_l3.json 未生成のため字幕・レンダは未着手、log/run_all.log もまだ無い。QA/納品/[DONE]は未実施。
- 見込み: ASR完了 13:25頃 → 字幕英訳 〜13:45 → レンダ+mux 〜15:00頃。

## 2026-12-16 13:05 配布PDFに無いスライドの再構成を実装 — Status: in_progress
- 本人指示: 配布PDFに無いスライドは画面キャプチャから資料を作り直して英訳して入れ込む。Macが落ちても再開できるようにする。
- 実装(作業/tool/): unk_seg.py(区間検出→unk/segments.json)→unk_build.py(台形補正+人物除外の中央値で画像化→Vision OCR→文字を消した背景)→unk_fix.py(同じスライドを統合・OCRをDifyで画像と見比べて補正→pdf/u1.pdf,u2.pdf)→translate_pdf.py(BX_U=1で幅制限)→pdf/u1_en.pdf,u2_en.pdf→plan_merge.py(v?/plan.json=plan.base.json+unk/plan_add.json、quad付き)。
- v1の面=投影画面のペイン[220,80]-[1272,650](PowerPoint編集画面の中央)。v2の4046-4204=タイトル1枚(英訳済)。v2の3880-4046は風景写真(文字なし→置換なし)。
- 既知の限界: 場面転換アニメ中のスライド(v1 約4930-5090)は重なって見える/5192-5228は未置換/OCRで拾えない細字は日本語のまま。納品時に本人へ「参考品質、元PPTXがあれば差し替え可」と伝える。
- 再開: tool/run_all2.sh(段階ごとにlog/state/*.done)、tool/resume.sh を launchd(com.bxen.resume、5分間隔)が呼ぶ。ALLDONEで自動停止。run_all2は asr.py(元の文字起こし)の完了を待ち、落ちていれば asr2.py(10分ごと保存)で続ける。subsはsubs_cache.json、renderは out/*.mp4.part→完成後に改名。
- 次: ASR完了(13:30頃)→字幕→レンダ→mux(log/run_all.log に ALLDONE)→QA→元フォルダ共有/へ別名保存(_EN_20261216.mp4 + .srt + 英訳PDF4本 + 再構成スライドPDF u1/u2)→Teams [DONE]→launchd(com.bxen.resume)が止まっているか確認。

## 2026-12-16 13:35 進捗確認 — Status: in_progress
- 文字起こし(v1/v2)・字幕英訳・再構成スライドは完了(log/state/subs_v1,subs_v2,unk .done)。レンダ中: 全22チャンク中 完了2(v1_c00,c04)、5並列で実行中。run_all2.sh と launchd(com.bxen.resume)は稼働。
- 見込み: レンダ完了14:30頃→連結+音声mux→QA→納品(共有/へ別名保存)→Teams [DONE]。ALLDONE が log/run_all.log に出たら QA へ。

## 2026-12-16 16:55 納品 — Status: done
- 共有/ に保存: 動画2本 *_EN_20261216.mp4 + .srt、英訳PDF4本、画面再構成スライドPDF2本。Teams [DONE]送信、launchd com.bxen.resume は停止・plistは作業/tool/へ退避。
- mux失敗は run_all2.sh の `-f mp4` の位置が出力名の後だったため(修正済み)。
- 残る品質課題(本人へ報告済み、直すなら別名 _01): 英訳スライドの文字組み(枠内の単語分断・帯の右切れ・円内の行重なり・軸ラベルが矢印に重なる)→ tool/translate_pdf.py の枠内フィットを改善し、該当チャンクだけ再レンダ。アニメ中の再構成スライドは重なり、配布PDFに無いスライドは参考品質。

## 2026-12-16 夕 修正版(_01)作業中 — Status: in_progress
- 本人指示: 資料翻訳ツールを使う(レイアウト崩れ)/日本語のままのスライドも英語に/英語字幕をもっと大きく(画面下の部分を広く使ってよい)。修正版は別名 _01 で共有/へ。
- 英訳: tool/shiryo_run.py 出力dir in.pdf…(資料翻訳ツールv0.9.2をheadless実行)。agenda,u2=済(pdf_v2/*_en.pdf)、d12,d13,d14,u1=実行中。
- 配布PDFに無いスライド: tool/unk2.py(画面キャプチャ画像のみのPDF u1/u2+unk/plan_add.json、不足10区間を追加。旧版はpdf/_v1/)→ツールの画像翻訳(log/gap/imgtest.pdfで動作確認中)。
- 残り: ①plan.base.jsonに漏れ区間追加(ncc点数が低くても次点差≥0.05なら採用: v1 500-528 d12p1,736-762 p5,764-858 p6,976-986 p8,988-1072 p9,1074-1114 p10,1116-1156 p11,1376-1444 p14,2020-2042 p20,2044-2082 p21,2798-2804 d13p1,3076-3164 d13p8、v2 2-24 d14p1,516 p12,1268 p24,1518 p31,1734 p34,1804 p36,1808 p39,2436-2470 p55,2808/3150 p62)、unk区間と重なるbaseは削る→plan_merge.py ②render.py: ページは pdf_v2/*_en.pdf、字幕は約50pt・2行・半透明の下地、長いcueは時間分割(行を捨てない) ③全22チャンク再レンダ(out/を退避)→mux(run_all2.sh)→QA→_01で納品(mp4,srt,PDF)→Teams [DONE]。

## 2026-12-16 17:27 _01版 描画中 — Status: in_progress
- 本人は「1本だけでも先に送りたい」。v1の目安18:00と回答(2本目からに変更なら17:45ごろ)。
- 完了: 英訳(資料翻訳ツール、pdf_v2/。画像だけのPDFは文字が無いと止まる/画面写真は画像翻訳できない)、記号の□は tool/fix_glyph.py(適用済み)、plan_merge.py(漏れ区間追加済み)、render.py(大きい字幕・高速化)。
- 実行中: tool/run_chunks.sh で v1 c00-06,12,13(nohup、log/run_all.log)。tool/unk3.py で u1/u2 を文字ありPDFに再構成。
- 残り: unk3完了→shiryo_run.py pdf_v2 pdf/u1.pdf pdf/u2.pdf→fix_glyph不要確認→plan_merge.py→run_chunks.sh v1:07〜v1:11→mux(run_all2.shの5の方法、out/v1_EN.mp4)→コマ確認→共有/へ *_EN_20261216_01.mp4 と .srt→本人に報告→v2(run_chunks.sh v2:00〜07)も同様→英訳PDF(_01)も納品→Teams [DONE]。

## 2026-12-16 17:55 2本目(125832)納品済み — Status: in_progress
- 共有/ に *125832*_EN_20261216_01.mp4/.srt と 1-4 英訳PDF _01。旧版は共有/共有_old/20261216/。
- 追加修正: tool/fix_overlay.py(半透明の幕の下の文字が前面に出るページ: d13 p15,33 / d14 p36,45,50,52,62 を差し替え済み)。
- 注意: pkill -f "tool/render.py" は自分のシェルも殺す。run_chunksは nohup、Bashのforeground上限10分。
- 残り(1本目094457): run_chunks v1 c00-06,12,13 実行中 → u1: unk3.py(文字ありPDF化)→shiryo_run.py pdf_v2 pdf/u1.pdf→plan_merge.py→run_chunks v1:07..11→mux(concat+元音声)→確認→_01で納品→英訳PDF 1-2,1-3,アジェンダ,画面再構成 も_01、旧版は共有_oldへ→_oldはオンライン専用化→Teams [DONE]。

## 2026-12-16 19:05 _01版 2本とも納品 — Status: done
- 共有/ に動画2本+srt、英訳PDF(1-2,1-3,1-4,アジェンダ,画面再構成2本) すべて _01。旧版は共有/共有_old/20261216/(オンライン専用化を実行)。Teams [DONE]送信。
- 残る限界(本人へ報告): 図・画像内の一部の日本語、撮影画面から再構成した区間は参考品質(p5/p10/p11は簡素な手組み)、遷移中の短い3区間は日本語のまま。全編の通し視聴はしていない。

## 2026-12-17 朝 PDFの指摘対応 — Status: in_progress
- 指摘: 1-3のp12-19に日本語残り/p32,33はみ出し、1-4のp21重なり/p34/p50謎の文字。原因はツール(翻訳JSON失敗でまとまりごと未翻訳、周りを見ない配置)とp50は前回のfix_overlay後処理。
- 翻訳ツールをv0.9.3に改修(PDF翻訳ツール/02_ブラウザ版/src、新規layout.js、旧ソースはsrc_old/20261217)。出力は作業/pdf_v3/。最終の全ページ点検中。
- 残り: 共有/へ _EN_20261217 で納品(1-2,1-3,1-4,アジェンダ)→旧版を共有_oldへ / 本人追加指示: ChatGPT Sites全社版・GBC2版をv0.9.3へ差替+アレココ紹介ページ(SitePages id=65)の更新履歴に追記し新しい順に並替+更新履歴.md → [[feedback_translation_tool_release_flow]]

## 2026-12-17 8:55 — Status: in_progress(全社版Sitesのみ残り)
- 納品済: 共有/の1-2,1-3,1-4,アジェンダ _EN_20261217.pdf(旧版は共有_old/20261217、オンライン専用化済)。動画内のスライドは12/16版のまま。
- 翻訳ツールv0.9.3(dist、sha256 16334197…)。更新履歴.md追記済。GBC２版Sites差し替え済。
- アレココ(id=65)の更新履歴は新しい順に並べ替えて公開済。v0.9.3の行は未追記。
- 残り: 全社版Sites(shiryohonyaku-tool)差し替え(TLS証明書エラー、scratchpad/swap.pyの手順)→成功したら history.py publish addnew 相当で「2026/12/17 資料翻訳ツールを更新(v0.9.3)。訳文が日本語のまま残る不具合と、文字の重なり・はみ出しを改善。色付きの帯や強調、図の中の文字の扱いも改善」を更新履歴の先頭に追記。
