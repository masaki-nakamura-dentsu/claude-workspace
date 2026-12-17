
## 2026-12-14 Record.m4a 日本語アクセント分析
- Status: done
- whisper(small/large-v3)+Praatでピッチ解析。普段=平板なのに「ふだ↓ん」型、技術で山が2つ、全体が平坦。環境: scratchpad v11(faster-whisper, parselmouth)

## 2026-12-14 Record.m4a 本人声TTS+LR作成
- Status: done
- home_tts(Qwen3+v1)を16フレーズ分実行→Macでatempo時間合わせ。Kyoko版も作成。本人指示で以後TTSは自宅Windows既定(memory feedback_voice_tts_default_home_windows)

## 2026-12-14 Record.m4a TTS ゆっくり化(作業フォルダ Photographer/2026/20261214Sallyさん発音チェック)
- Status: done(本人の聴取待ち)
- 原因: slow.wav(元録音の抜粋・文面重複)が癖と幻聴を引継ぎ→A3/A5参照に変更。全文1回生成は崩壊(うううう)。Qwen3 Baseに速度パラメータ無し。
- 有効策: **参照音声を0.75倍に遅くした版(ffmpeg atempo、参照のみ)+文のまとまり(数秒〜12秒)単位で生成**→元の話速に一致(比0.92〜1.15)。max_new_tokens=400で暴走防止。出力は05_修正版/*_03.m4a。m4aの既定アプリはQuickTimeに変更済み(NSWorkspace.setDefaultApplication)。

## 2026-12-14 Sallyさんへの指摘返信文の下書き
- Status: done(本人の確認待ち)
- 質問「どの部分のアクセントを直せばよいか」への返信文。優先4語(エージェント/アイデア/パートナー/技術的な)+不明瞭4語+全体。出力: 20261214Sallyさん発音チェック/07_返信文下書き_Sallyさん宛_20261214.txt
