import sys, json, time, torch, soundfile as sf, os
j = json.load(open(sys.argv[1], encoding="utf-8"))
from qwen_tts import Qwen3TTSModel
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cuda:0", dtype=torch.bfloat16, attn_implementation="sdpa")
os.makedirs(j["outdir"], exist_ok=True)
prompts = {}
for name, r in j["refs"].items():
    prompts[name] = m.create_voice_clone_prompt(ref_audio=r["wav"], ref_text=r["text"])
for run in j["runs"]:
    for i in j["idx"]:
        t = time.time()
        torch.manual_seed(run.get("seed", 1))
        wavs, sr = m.generate_voice_clone(text=j["texts"][str(i)], language="Japanese", voice_clone_prompt=prompts[run["ref"]], **run.get("params", {}))
        sf.write(f'{j["outdir"]}\\{run["label"]}_{i}.wav', wavs[0], sr)
        print(run["label"], i, "audio", round(len(wavs[0])/sr, 2), "gen", round(time.time()-t, 1), flush=True)
print("BATCH_DONE")
