import sys, time, torch, soundfile as sf
sys.path.insert(0, r"D:\tts"); from common_job import load
j = load()
from qwen_tts import Qwen3TTSModel
t = time.time()
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
print("load", round(time.time()-t, 1), flush=True)
kw = dict(ref_text=j["ref_text"]) if j.get("ref_text") else dict(x_vector_only_mode=True)
t = time.time()
wavs, sr = m.generate_voice_clone(text=j["text"], language="Japanese", ref_audio=j["ref"], **kw)
sf.write(j["out"], wavs[0], sr)
print("gen", round(time.time()-t, 1), "audio", round(len(wavs[0])/sr, 1), flush=True)
