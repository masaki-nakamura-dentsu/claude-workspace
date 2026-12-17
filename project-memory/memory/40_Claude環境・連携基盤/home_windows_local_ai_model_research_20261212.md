---
name: home_windows_local_ai_model_research_20261212
description: 自宅Windows(RTX3090 24GB)に入れるLLM・画像・動画モデルの2026-12-12時点リサーチ結果と判断材料
metadata:
  type: project
---

自宅Windows(desktop-ryzen5950, RTX3090 24GB)を LLM+画像+動画に使うための調査(2026-12-12)。LLMは現行Ollama(qwen3.8:27b)、画像・動画は未導入でComfyUI想定。[[ollama_qwen_remote_backend]]

- LLM: Qwen3.8-27B(2026-08-14, Apache2.0)が現行。**Qwen4-35B-A3B が2026-12-04に公開**(Apache2.0, MoE, 画像・動画入力, 1M文脈, GGUFあり)=最優先で試す。他の候補: Gemma 3 27B / gpt-oss-20b / GLM-4.7-Flash。
- 画像: Qwen-Image-2.1(7B、日本語文字描画が強い、透過RGBA)は**Qwen Research License=商用は別ライセンス要**。FLUX.2 [dev](GGUF Q4)、Z-Image-Turbo、FLUX.2 klein。
- 動画: オープン重みの最新は**Wan 2.2止まり**(2.5/2.6/2.7はAPIのみが有力)。音声同時生成ならLTX-2.3(オープン)。3090はfp8演算非対応=遅い。
- 注意: VRAMは同時使用不可(画像/動画前に `ollama stop`)。数字は二次情報が多く、導入前にHFのモデルカードで確認。

**Why:** 本人が最新モデルを調べて画像・動画も作れる環境にしたい意向。 **How to apply:** 導入前に商用可否(会社業務で使うなら特に)とモデルカードの数値を確認。

## 導入状況(2026-12-12)
- 自宅Windows: RTX3090 24GB / RAM 128GB / Ryzen9 5950X / ドライバ610.88。空き: C=21GB(入れない)、D=1.5TB、E=237GB、F=907GB。Ollamaモデルは D:\ollama_models。
- **ComfyUI 0.48.0 を D:\ComfyUI に導入済み**(uvは D:\tools\uv、venvは D:\ComfyUI\.venv、torch 2.11+cu128、CUDA認識OK)。Python/wingetはWindows本体に無いのでuv経由。
- 起動: ssh win-home でWMI(Win32_Process.Create)から `main.py --listen 0.0.0.0 --port 8188`(ログ D:\ComfyUI_run.log)。LAN/Tailscaleから http://192.168.0.11:8188 。ファイアウォール規則「ComfyUI 8188」(ローカルサブネットとTailscaleのみ)。認証なし。
- ssh経由のPowerShellは `-EncodedCommand`(UTF-16LE base64)で渡す。出力はcp932。
- 注意: win_power.sh shutdown はOllamaの処理中しか見ない。ComfyUI生成中は止めない(要確認)。
- モデル(重み)は未ダウンロード。

## 試し生成・実測結果(2026-12-12)
- モデル導入済み: Z-Image-Turbo / FLUX.2-dev Q4_K_M / LTX-2.3 distilled Q4_K_M(音声付き) / qwen4:35b-a3b。
- 速度(3090): Z-Image 1024px 15秒 / FLUX.2 1024px 20step 約130秒(初回込み) / LTX-2.3 768x512 2秒動画 約48秒(初回込み、音声あり) / qwen4 生成約65 tok/s(41%CPU/59%GPU)。
- どの画像・動画モデルも看板などの文字は崩れる。文字入れはQwen-Image系(商用は要ライセンス)。
- Ollama: 既存(11434)は0.32.15でqwen4不可。新版は D:\ollama_new(v0.40.22)をポート11435で別起動して使う。公式インストーラはssh側ユーザーに入るため使えない。
- ComfyUIワークフロー作成のコツは work_status/home_windows_model_research_20261212.md を参照。
