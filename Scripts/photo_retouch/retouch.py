#!/usr/bin/env python3
"""写真の現像・仕上げを指示ファイルで実行する(原本は変更しない)。
  retouch.py run job.json            RAW/画像 → 現像レシピ → Photoshop仕上げ → PSD+JPG
  retouch.py stack out_dir img... [--mode focus|median|mean]
                                    focus=被写界深度合成 / median=動く物を消す / mean=ノイズ低減(三脚固定の同一構図)
  retouch.py recipes                 現像レシピ一覧
  retouch.py presets                 レシピをLightroom/Camera Rawのプリセットとして登録
job.json 例:
 {"input":"a.dng", "out_dir":"Output", "recipe":"nakamura_base", "crs":{"Exposure2012":0.2},
  "steps":[["lumaMasks"],["lumaCurve","Lights2",-12],["spot",0.5,0.6,0.15,0.2,14],["vignette",10]], "output_sharpen":25,
  "export":["web","wpy"], "psd":true}
"""
import datetime, json, os, shutil, subprocess, sys, tempfile, uuid
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "adobe_cli"))
from common import run_js  # noqa: E402

RAW = {".arw", ".cr2", ".cr3", ".nef", ".raf", ".orf", ".rw2", ".dng"}
STEPS = {"lumaMasks", "lumaCurve", "spot", "dbLayers", "vignette", "freqSep", "orton", "sharpen", "heal", "curves",
         "localContrast", "labBoost", "zoneCurve", "tint", "glow"}
# name: (長辺px, プロファイル, 上限MB, JPEG品質)
EXPORTS = {
    "web": (2048, "sRGB IEC61966-2.1", None, 10),
    "wpy": (1920, "Adobe RGB (1998)", None, 10),   # Wildlife Photographer of the Year 応募
    "nlpa": (4000, "sRGB IEC61966-2.1", 8, 12),    # Natural Landscape Photography Awards
    "sony": (4000, "sRGB IEC61966-2.1", 5, 11),    # Sony WPA(1-5MB)
    "full": (None, "sRGB IEC61966-2.1", None, 12),
}
PRESET_DIR = Path.home() / "Library/Application Support/Adobe/CameraRaw/Settings"

def recipes():
    return {k: v for k, v in json.loads((HERE / "recipes.json").read_text()).items() if not k.startswith("_")}

def free_path(d, stem, ext):
    base = f"{stem}_{datetime.date.today():%Y%m%d}"
    p, n = Path(d) / f"{base}{ext}", 0
    while p.exists():
        n += 1
        p = Path(d) / f"{base}_{n:02d}{ext}"
    return p

def fmt(v):
    return f"+{v}" if isinstance(v, (int, float)) and v > 0 else str(v)

def prepare_input(src, crs, curve, work):
    """RAWは作業用コピーに現像値を持たせる。DNGは埋め込み、他はXMPサイドカー。"""
    dst = Path(work) / src.name
    shutil.copy2(src, dst)
    if src.suffix.lower() not in RAW:
        if crs or curve:
            raise SystemExit("現像レシピはRAW/DNGのみ。JPEG/TIFFは steps だけ指定する。")
        return dst
    if not (crs or curve):
        return dst
    args = [f"-XMP-crs:{k}={v if k == 'ConvertToGrayscale' else fmt(v)}" for k, v in crs.items()]
    args.append("-XMP-crs:HasSettings=True")
    if crs.get("ConvertToGrayscale") == "True":
        args.append("-XMP-crs:Look=")  # 埋め込みプロファイル(Adobe Color等)がモノクロ指定を上書きするため外す
    if curve:
        args.append("-XMP-crs:ToneCurveName2012=Custom")
        args += [f"-XMP-crs:ToneCurvePV2012={x}, {y}" for x, y in curve]
    if src.suffix.lower() == ".dng":
        cmd = ["exiftool", "-m", "-q", "-overwrite_original", *args, str(dst)]
    else:
        side = dst.with_suffix(".xmp")
        if src.with_suffix(".xmp").exists():
            shutil.copy2(src.with_suffix(".xmp"), side)
        cmd = ["exiftool", "-m", "-q", "-overwrite_original", "-XMP-crs:ProcessVersion=11.0", *args, str(side)]
    subprocess.run(cmd, check=True, capture_output=True)
    return dst

def j(v):
    return json.dumps(v, ensure_ascii=False)

def run(job_path):
    job = json.loads(Path(job_path).read_text())
    base = Path(job_path).resolve().parent
    src = (base / job["input"]).resolve()
    out = (base / job.get("out_dir", "Output")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    rec = recipes()[job["recipe"]] if job.get("recipe") else {"crs": {}}
    crs = {**rec["crs"], **job.get("crs", {})}
    steps = []
    for st in job.get("steps", []):
        if st[0] not in STEPS:
            raise SystemExit(f"不明なstep: {st[0]} (使えるのは {sorted(STEPS)})")
        steps.append(f"{st[0]}({', '.join(j(a) for a in st[1:])});")
    stem = job.get("name", src.stem)
    with tempfile.TemporaryDirectory() as work:
        inp = prepare_input(src, crs, job.get("curve", rec.get("curve")), work)
        lines = [(HERE / "lib.jsx").read_text(), "var log=[];",
                 f"var d0=app.open(new File({j(str(inp))}));",
                 "if(d0.mode!=DocumentMode.RGB) d0.changeMode(ChangeMode.RGB);",
                 "d0.bitsPerChannel=BitsPerChannelType.SIXTEEN;", "try {", *steps]
        if job.get("psd", True):
            p = free_path(out, stem, ".psd")
            lines.append(f"savePsd({j(str(p))}); log.push('PSD '+{j(str(p))});")
        for name in job.get("export", ["web"]):
            edge, prof, mb, q = EXPORTS[name]
            p = free_path(out, f"{stem}_{name}", ".jpg")
            lines.append(f"log.push({j(name)}+' '+exportJpg({j(str(p))},{j(edge)},{j(prof)},{j(mb)},{q},{j(job.get('output_sharpen', 0))})+' '+{j(str(p))});")
        lines += ["} finally { d0.close(SaveOptions.DONOTSAVECHANGES); }", "log.join('\\n');"]
        print(run_js("psh", "\n".join(lines), timeout=900))

def pixel_stack(out, images, mode):
    """median/mean合成。位置合わせはしないので三脚固定の現像済みJPEG/TIFF/PNG(8bit)を使う。"""
    import numpy as np
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    ims = [Image.open(i) for i in images]
    if len({im.size for im in ims}) != 1:
        raise SystemExit("画像サイズが揃っていない")
    icc = ims[0].info.get("icc_profile")
    arr = [np.asarray(im.convert("RGB")) for im in ims]
    h = arr[0].shape[0]
    res = np.empty_like(arr[0])
    for y in range(0, h, 512):  # 帯ごとに処理してメモリを抑える
        band = np.stack([a[y:y + 512] for a in arr])
        v = np.median(band, axis=0) if mode == "median" else band.mean(axis=0)
        res[y:y + 512] = np.clip(v + 0.5, 0, 255).astype(np.uint8)
    p = free_path(out, Path(images[0]).stem + f"_{mode}", ".tif")
    Image.fromarray(res).save(p, compression="tiff_lzw", icc_profile=icc)
    print(p)

def stack(out_dir, images, mode="focus"):
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    p = free_path(out, Path(images[0]).stem + f"_{mode}", ".psd")
    if mode != "focus":
        return pixel_stack(out, images, mode)
    call = f"focusStack({j([str(Path(i).resolve()) for i in images])})"
    code = (HERE / "lib.jsx").read_text() + f"\nvar d={call}; savePsd({j(str(p))}); d.close(SaveOptions.DONOTSAVECHANGES); {j(str(p))};"
    print(run_js("psh", code, timeout=900))

def preset_xmp(key, r):
    attrs = "\n".join(f'   crs:{k}="{v if isinstance(v, str) else fmt(v)}"' for k, v in r["crs"].items())
    curve = ""
    if r.get("curve"):
        li = "".join(f"<rdf:li>{x}, {y}</rdf:li>" for x, y in r["curve"])
        curve = f"   <crs:ToneCurvePV2012><rdf:Seq>{li}</rdf:Seq></crs:ToneCurvePV2012>\n"
        attrs += '\n   crs:ToneCurveName2012="Custom"'
    uid = uuid.uuid5(uuid.NAMESPACE_URL, "photo_retouch/" + key).hex.upper()
    alt = lambda t, v: f'   <crs:{t}><rdf:Alt><rdf:li xml:lang="x-default">{v}</rdf:li></rdf:Alt></crs:{t}>\n'
    return f'''<x:xmpmeta xmlns:x="adobe:ns:meta/">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about="" xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
   crs:PresetType="Normal" crs:UUID="{uid}" crs:SupportsAmount="False"
   crs:SupportsColor="True" crs:SupportsMonochrome="True" crs:SupportsSceneReferred="True"
   crs:SupportsOutputReferred="True" crs:ProcessVersion="11.0" crs:HasSettings="True"
{attrs}>
{alt("Name", r["label"])}{alt("Group", "受賞手法スタディ")}{curve}  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
'''

def presets():
    PRESET_DIR.mkdir(parents=True, exist_ok=True)
    for k, r in recipes().items():
        (PRESET_DIR / f"claude_{k}.xmp").write_text(preset_xmp(k, r))
        print(PRESET_DIR / f"claude_{k}.xmp")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["run"]:
        run(a[1])
    elif a[:1] == ["stack"]:
        mode = "focus"
        if "--mode" in a:
            i = a.index("--mode"); mode = a[i + 1]; del a[i:i + 2]
        if mode not in ("focus", "median", "mean"):
            raise SystemExit("--mode は focus / median / mean")
        stack(a[1], a[2:], mode)
    elif a[:1] == ["recipes"]:
        for k, r in recipes().items():
            print(f"{k:20} {r['origin']:8} {r['label']}")
    elif a[:1] == ["presets"]:
        presets()
    else:
        print(__doc__)
