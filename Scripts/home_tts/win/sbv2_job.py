import sys, time, json, numpy as np, soundfile as sf
sys.path.insert(0, r"D:\tts"); from common_job import load
j = load()
from pathlib import Path
from huggingface_hub import hf_hub_download
from style_bert_vits2.constants import Languages
from style_bert_vits2.nlp import bert_models
from style_bert_vits2.tts_model import TTSModel
bert_models.load_model(Languages.JP, "ku-nlp/deberta-v2-large-japanese-char-wwm").float()
bert_models.load_tokenizer(Languages.JP, "ku-nlp/deberta-v2-large-japanese-char-wwm")
d = "jvnv-F1-jp"
f = [hf_hub_download("litagin/style_bert_vits2_jvnv", f"{d}/{n}") for n in ("config.json", "jvnv-F1-jp_e160_s14000.safetensors", "style_vectors.npy")]
m = TTSModel(model_path=Path(f[1]), config_path=Path(f[0]), style_vec_path=Path(f[2]), device="cpu")
m.load()
t = time.time()
sr, audio = m.infer(j["text"], language=Languages.JP, style=j.get("style", "Neutral"), style_weight=float(j.get("style_weight", 1.0)))
sf.write(j["out"], audio, sr)
print("gen", round(time.time()-t, 1), "audio", round(len(audio)/sr, 1), flush=True)
