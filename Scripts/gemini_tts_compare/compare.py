#!/usr/bin/env python3
"""同じ文・同じ声(Kore)をGeminiのTTSモデルごとに読ませてWAVで保存する。キーはmacOSキーチェーン(GEMINI_API_KEY)から読み、無ければ入力する。"""
import base64, getpass, io, json, pathlib, subprocess, urllib.error, urllib.request, wave

TEXT = ("こんにちは。今日は、同じ声でもモデルによって聞こえ方がどう変わるかを比べます。"
        "2026年11月30日、気温は12度です。ゆっくり話すところと、少し明るく話すところも聞いてみてください。")
VOICE = "Kore"
MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts",
          "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
API = "https://generativelanguage.googleapis.com/v1beta/"
OUT = pathlib.Path.home() / "Desktop" / "gemini_tts_compare"


def request(model, key):
    if model.startswith("gemini-3.8"):
        url = API + "interactions"
        body = {"model": model,
                "input": [{"type": "user_input", "content": [{"type": "text", "text": TEXT}]}],
                "response_format": {"type": "audio"},
                "generation_config": {"speech_config": [{"voice": VOICE}]}}
    else:
        url = API + f"models/{model}:generateContent"
        body = {"contents": [{"parts": [{"text": TEXT}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                    "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"x-goog-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        res = json.load(r)
    if "steps" in res:
        data = [c["data"] for s in res["steps"] if s.get("type") == "model_output"
                for c in s.get("content", []) if c.get("type") == "audio"][-1]
    else:
        data = res["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
    return base64.b64decode(data)


def to_wav(audio):
    if audio[:4] == b"RIFF":
        return audio
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(audio)
    return buf.getvalue()


def main():
    key = subprocess.run(["security", "find-generic-password", "-s", "GEMINI_API_KEY", "-w"],
                         capture_output=True, text=True).stdout.strip()
    key = key or getpass.getpass("Gemini APIキー(無料枠)を貼り付けてEnter(画面には出ません): ").strip()
    OUT.mkdir(exist_ok=True)
    for m in MODELS:
        try:
            path = OUT / f"{m}_{VOICE}.wav"
            path.write_bytes(to_wav(request(m, key)))
            print("OK ", path.name)
        except urllib.error.HTTPError as e:
            print("NG ", m, e.code, e.read().decode(errors="replace")[:300])
        except Exception as e:
            print("NG ", m, type(e).__name__, e)
    subprocess.run(["open", str(OUT)])


if __name__ == "__main__":
    main()
