Status: done
2026-12-12 自宅Windows向けLLM/画像/動画モデルの最新調査(Dify gemini+WebSearch)。結果は home_windows_local_ai_model_research_20261212。DifyのGPT側は "gpt-5.6-terra not exist" で失敗(dify_web.pyのモデル名要修正)。

## 2026-12-12 続き(導入作業)
- 自宅Windowsを win_power.sh wake で起動。ComfyUI 0.48.0 を D:\ComfyUI に導入、:8188で稼働(起動方法はmemory home_windows_local_ai_model_research_20261212)。ComfyUI-GGUFノード導入済み。
- モデルDL中(約120GB): D:\dl.ps1 をWMIで分離起動、ログ D:\ComfyUI_dl.log(各ファイルの END 行、最後に ALL DONE)。内容=Z-Image-Turbo(bf16+qwen_3_4b+ae)、LTX-2.3 distilled-1.1 UD-Q4_K_M GGUF+connectors+video/audio VAE+gemma_3_12B fp8、FLUX.2-dev Q4_K_M+mistral fp8+vae、ollama pull qwen4:35b-a3b(36GB、24GBに全載せ不可)。
- 次: ALL DONE後 → ComfyUIを再起動して各モデルで試し生成(Z-Image/LTX-2.3/FLUX.2)、qwen4の速度実測、結果をmemoryに追記。生成が終わったら win_power.sh shutdown(ComfyUI生成中は止めない)。
- ssh+PowerShellは -EncodedCommand(UTF-16LE base64)、出力cp932。ヘルパー: scratchpad/winps.sh(消える可能性あり、再作成可)。
- 15:40頃: ComfyUI-GGUFノードはdl.ps1内のgit cloneが失敗していたので手動で導入し直し(+pip gguf)、ComfyUI再起動済み(UnetLoaderGGUF確認)。
- Z-Image-Turbo 試し生成OK(1024px・8step・15秒、日本語看板文字は崩れる=文字入れ用途はQwen-Image系が必要)。APIワークフロー: scratchpad/wf_zimage.json / wf_flux2.json / wf_ltx.json、実行 comfy_run.py(scratchpadは消える可能性あり)。
- LTX-2.3は ckpt_name がcheckpointsフォルダ参照 → DL後に connectors と audio_vae を models/checkpoints にコピーが必要。DL完了後にFLUX.2→LTXの試し生成。

## 2026-12-12 16:00 試し生成(続き)
- DL: 15:52 ALL DONE。ただし `ollama pull qwen4:35b-a3b` は失敗(exit=1)。原因=Ollama 0.32.15が古く「最新版をDLせよ」と拒否。
- LTX connectors/audio_vae を models/checkpoints にコピー済み。
- FLUX.2-dev Q4_K_M(1024px, 20step, euler, FluxGuidance4.0): 初回読み込み込み129.5秒、成功。内容一致は高いが看板文字は崩れる。
- LTX-2.3 distilled Q4_K_M(768x512, 49f≒2秒, 8step ManualSigmas, cfg1.0): 初回読み込み込み48.2秒、h264+aac(音声入り)で成功。看板文字は崩れる。
- WF: scratchpad/wf_flux2.json, wf_ltx.json, comfy_run.py(消える可能性あり)。LTXはLTXAVTextEncoderLoader(gemma+connectors)+LTXVAudioVAELoader+LTXVConcatAVLatent、ManualSigmas "1.0,0.99375,0.9875,0.98125,0.975,0.909375,0.725,0.421875,0.0"。FLUX.2はCLIPLoader type=flux2+Flux2Scheduler+EmptyFlux2LatentImage。
- 未了: Ollama更新(D:\OllamaSetup.exe 2.0GB 取得済み・署名Valid。実行は自動モード判定でブロック→本人の許可待ち)→qwen4 pull→速度実測。win_power.sh shutdown もqwen4後に実施(未実行)。

## 2026-12-12 17:30 Ollama更新・qwen4実測(完了)
- 公式インストーラは ssh側ユーザー(maxakisan)のプロファイルに入ろうとしてコピー失敗→ロールバック。既存Ollama(0.32.15, maxak側)は無傷。
- 代替: ollama-windows-amd64.zip v0.40.22 を D:\ollama_new に展開。起動は WMIで `OLLAMA_HOST=127.0.0.1:11435 OLLAMA_MODELS=D:\ollama_models D:\ollama_new\ollama.exe serve`(ログ D:\ollama_new_serve.log)。既存の11434とは別。使うときは都度起動、終了後に止める。
- `qwen4:35b-a3b` pull成功(36GB)。実測(RTX3090、ctx32768): 2回目 生成64.7 tok/s・prompt 628 tok/s。1回目はロード96秒込みで14.8 tok/s。ollama psは41%CPU/59%GPU(24GBに全載せ不可でもMoEで実用速度)。
- 全作業完了。Status: done。Windowsは win_power.sh shutdown で停止。

## 2026-12-13 モデル使い分けをmemoryに記録
- 40_Claude環境・連携基盤/home_windows_model_usage_guide.md を作成し INDEX に追記。Windowsはシャットダウン済み。Status: done。

## 2026-12-13 音声合成モデルの調査
- Dify(gemini)の結果は2024-25年止まりで古かったため、WebSearchで補った。候補: Qwen3-TTS(2026-01公開, Apache2.0, 日本語・3秒クローン)を第一候補、日本語品質ならStyle-BERT-VITS2/AivisSpeech、日本語特化はIrodori/Sarashina-TTS(Sarashinaクローンは非商用)、商用保険はCosyVoice2/VoxCPM2/Chatterbox Multilingual V3。Fish Speech・F5-TTSの公式重みは非商用。VRAM・ComfyUI対応は未確認。
- 導入は未着手(本人の判断待ち)。次: 比較サンプル音声の有無を調査→Qwen3-TTSを試す。

## 2026-12-13 音声合成の聴き比べ作成(進行中)
- 目的: Qwen3-TTS / Style-BERT-VITS2 / Irodori を同じ文・同じ参照音声で聴き比べ。参照は ①macOS Kyoko(`say`) ②本人の声(~/Downloads/新規録音 11.m4a, 20.8秒, 読み原稿は私が作成)の2種。
- Windows側: D:\tts に3環境(qwen=venv, Irodori-TTS=uv sync, sbv2=venv)。UV_CACHE_DIR=D:\tts\uvcache 必須(Cは満杯)。HF_HOME=D:\tts\hf。出力 D:\tts\out。実行は WMI分離起動(scratchpad/launch.sh, batch.cmd)。
- 完了: Qwen3-TTS(1.7B-Base; 読み込み84秒/18秒音声を約60秒)、Irodori v5-Small(Kyoko/本人)。Qwen本人声も生成済み。
- SBV2が未完: pyannote.audio導入でtorchがCPU版に置換(cu128で入れ直し済)、torchcodecにFFmpeg共有DLL要(D:\tts\ffmpeg\...\bin をPATHに)、numpyが pyopenjtalk(2.5.5でdtype不一致)/transformers(1.26でnp.long無し)と衝突、TTSModel.infer に style_vec 引数なし(要 style_wav か style_vec 相当の別API確認)。
- 注意: SBV2は声のクローンではなく「スタイル」だけ参照音声から反映(聴き比べ表に明記)。
- Status: in_progress

## 2026-12-13 音声合成の聴き比べ完了
- 成果物: ~/Desktop/tts_compare_20261213/index.html(audio/にWAV11本)。本人声(20.8秒)とKyokoの2参照 × Qwen3-TTS/Irodori v5-Small/SBV2(jvnv-F1-jp)。
- 実測: Qwen3-TTS 18秒分を約60秒(読込84秒)、Irodori 約23秒(初回140秒)、SBV2 約7秒(CPU)。Qwen本人声(参照+書き起こし)は16.4秒で他より短い=聴いて確認が必要。
- SBV2の落とし穴: numpyは1.26+scipy1.13.1(pyopenjtalk用)、pyannote.audioはnumpy2が必要なので別venv(D:\tts\sv)でstyleベクトルだけ作り、style_vectors.npyに行追加(config.data.style2id と num_styles も更新)。DeBERTaは.float()、実行はCPU。
- 本人の声の聴き比べ評価(どれが似ているか)はまだ。Windowsは win_power.sh shutdown 済み。Status: done

## 2026-12-13 音声合成の運用整備(完了)
- 本人の聴取: Irodori+本人声を既定、感情はStyle(SBV2)、Qwenは使える状態で保持。
- Scripts/home_tts/tts.py 作成(wake→scp→ssh実行→取得→必要なら自動shutdown)。3エンジンとも実機テストOK。Windows停止済み。Status: done

## 2026-12-13 TTS既定をQwen3-TTSへ変更
- 家族の評価でIrodoriよりQwen3-TTSが良い → tts.pyの既定をqwenに変更、memory(home_windows_model_usage_guide)更新。まだ本人の声に似ていない → 追加録音を本人に依頼(声質向上のため)。Status: done

## 2026-12-13 追加録音で参照音声を作成・聴き比べ
- 本人録音8本(A1〜A5,B1,笑い/感嘆,数字英語)を Scripts/home_tts/voices/raw/ に wav化。参照候補: v1(A1,11秒)/v13(A1+A3,26秒)/v123(A1+A2+A3,37秒)+書き起こし.txt。
- Qwen3で同一文を生成: ~/Desktop/tts_compare_20261213b/qwen_{my,v1,v13,v123}.wav(各43〜69秒)。Windows停止済み。本人の聴取待ち(どれが似ているか→既定voiceを差し替え)。Status: in_progress
- 本人/家族の聴取: qwen_v1が最も近い→tts.py既定voiceをv1に変更。助言=声がやや高い・語尾が少し上がる。ピッチ+1〜3半音版を ~/Desktop/tts_compare_20261213b/pitch_v1_plus{1,2,3}.wav に作成(rubberband)。Status: in_progress
- 本人判断: ピッチ変更は不要、v1のまま。ピッチ試作wavは削除。Status: done
