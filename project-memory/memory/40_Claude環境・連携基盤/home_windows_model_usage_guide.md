---
name: home_windows_model_usage_guide
description: 自宅Windows(RTX3090)の画像・動画・LLMモデルの使い分け(2026-12-12の試し生成に基づく)
metadata:
  type: project
---

自宅Windowsに入れたモデルの使い分け。速度と所感は2026-12-12の試し生成(各1回)。詳細・起動方法は [[home_windows_local_ai_model_research_20261212]]。

- **Z-Image-Turbo**(画像): 1024px約15秒。日常の試作・下書き・大量にラフを出す用途。
- **FLUX.2-dev Q4_K_M**(画像): 1024px約130秒。1枚の品質重視(構図・再現度)。顔はやや人形的。
- **LTX-2.3 distilled Q4_K_M**(動画+音声): 768x512・約2秒が約48秒。短い下書き・素材用。長尺・高解像度は未検証。
- **qwen4:35b-a3b**(LLM): 生成約65 tok/s(41%CPU/59%GPU)。既定のローカルLLM候補。サーバーは D:\ollama_new を11435で別起動(既存11434は旧版でqwen4不可)。
- **文字入り画像**: どの画像・動画モデルも看板などの文字は崩れる。文字が要るならQwen-Image系(商用は別ライセンス要)か、生成後に文字を別で重ねる。
- VRAMは同時使用不可。画像/動画の前に `ollama stop`、ComfyUIの `/free` で解放。生成中・使用後の電源は win_power.sh(ComfyUI生成中は止めない)。

**Why:** 本人が「それぞれのモデルの使い分けを覚えておいて」と依頼(2026-12-13)。
**How to apply:** 自宅Windowsで画像・動画・ローカルLLMを選ぶとき、まずこの表で選ぶ。試し生成は各1回なので、比較を重ねたら更新する。

## 音声合成(2026-12-13 試し生成)
- 環境は D:\tts(qwen / Irodori-TTS / sbv2 / sv の各venv、UV_CACHE_DIRはD必須)。声クローンは Qwen3-TTS(Apache-2.0)と Irodori(MIT)。SBV2は参照音声から「スタイル」しか反映されずクローンではない。聴き比べは ~/Desktop/tts_compare_20261213。評価(似ているか)は本人の聴取待ち。

## 音声合成の運用(2026-12-13 本人の聴取で決定)
- **既定 = Qwen3-TTS(1.7B-Base) + 本人の声**(voices/my.wav+my.txt)。2026-12-13 家族に聴かせた評価でIrodoriよりQwen3が良かったため、Qwen3をベースにする(旧: Irodori既定)。ただしまだ本人の声に似ていないとのことで、品質向上のため本人の追加録音を使う方針(必要な録音は本人に案内済み)。
- **感情的に読ませたいときだけ Style-BERT-VITS2 の `--style`**(Happy/Sad/Angry/Fear/Surprise/Disgust/Neutral、`--weight`で強さ)。声は本人ではなく女性話者(jvnv-F1-jp)。
- **Irodori は比較用に保持**(`--engine irodori`)。
- 呼び出し: `.claude-sync/Scripts/home_tts/tts.py "文"`(`-f 原稿.txt` `-o out.wav` `--keep`)。Windowsが止まっていれば起こし、自分が起こした場合は終了後に落とす。出力既定 ~/Desktop/tts_out/。Windows側スクリプトは `tts.py --setup` で D:\tts に再配置。
- 実測(起動済み・1文): Irodori 45秒 / SBV2 27秒 / Qwen 37秒(モデル読込込み)。
- 参照音声は `Scripts/home_tts/voices/<name>.wav`(+`.txt`=書き起こし、Qwen用)。別の声を足すなら同名で置き `--voice <name>`。

## 参照音声の決定(2026-12-13 追加録音後)
- 既定voice = **v1**(A1録音1本・11秒、家族評価でQwen3の4候補中最も本人に近い)。my(旧20.8秒)・v13・v123より良かった=長い参照が良いとは限らない。
- 家族の助言: **もう少し声が高い／語尾が少し上がるのが本人の特徴**。本人判断(2026-12-13): **ピッチ補正はしない、v1のまま**。語尾上がりは必要なら参照録音の追加で対応。
- 録音素材は Scripts/home_tts/voices/raw/(A1〜A5,B1,笑い・感嘆,数字英語)。
