---
name: feedback_voice_tts_default_home_windows
description: 「私の声で読ませて/TTS」を頼まれたら、Seed-VC等を探さず自宅Windowsの home_tts(Qwen3-TTS+本人声v1)を自動で使う
metadata:
  type: feedback
---

本人の声のTTS・音声作成は、構築済みの自宅Windows(RTX3090)システムを**自動的に使う**。

- 呼び出し: `.claude-sync/Scripts/home_tts/tts.py "文"`(既定 Qwen3-TTS + voice v1)。詳細は [[home_windows_model_usage_guide]]。
- 長い原稿はフレーズごとに分けて生成し、Macで元録音の発話区間に合わせて atempo で時間合わせ(無音トリム→開始位置に配置)。LR比較(L=元録音, R=TTS)もこの方法。
- Windowsは自分が起こしたら最後に `windows_power/win_power.sh shutdown`(複数回呼ぶときは `--keep` で最後に落とす)。

**Why:** 2026-12-14 本人が「私の声のTTSは個人Windowsで構築済み。次回からこの方法を自動的に使って」と指示。私が先にMac側でKyoko(say)+Seed-VC(GitHub取得コード)を試そうとして止まった失敗が発端。
**How to apply:** 「私の声で」「本人の声で」「同じ原稿を正しい発音で」等は home_tts を最初に使う。macOS say(Kyoko)は声が本人でないので、比較用の「標準アクセント基準音源」にだけ使う。Seed-VC等の新規導入はしない。アクセントはQwen3任せなので、結果は聴いて確認してもらう。

## 速度を元録音に合わせる方法(2026-12-14 確定)
- **録音の引き延ばし(atempo等)は禁止**(本人指示)。音質が劣化するため。
- Qwen3-TTSに速度パラメータは無い。**参照音声の話速に追従する**ので、元録音(本人のゆっくりした発話)の一部を参照にする。`voices/slow.wav`+`slow.txt`(8.4秒、本人の遅い話速)。v1(既定)は元録音の約1.7倍速で読む。
- 手順: フレーズ単位(1〜3秒)に分けて `win/qwen_batch.py`(モデル1回読込・複数seed・複数ref)で生成→各フレーズを元録音の発話開始位置に配置(伸縮なし)。フレーズごとに、元の発話長に最も近いseedを自動選択。0.6〜1秒の短いフレーズだけslow参照だと1.4〜2倍長くなるので、v1参照を候補に加えて選ぶ。
- 結果: 全体の長さ比1.01(終端39.2秒/元39.1秒)、長いフレーズは±15%。temperature下げ(0.6)は逆に遅くなるので使わない。
- アクセントはQwen任せ(未制御)。聴いて確認してもらう。Windowsは使用後に shutdown。
