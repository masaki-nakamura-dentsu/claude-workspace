#!/usr/bin/env python3
"""自宅Windows(RTX3090)の音声合成。個人Macから呼ぶ。2026-12-13 作成。

  tts.py "読ませる文"                      既定: Qwen3-TTS + 本人の声 → ~/Desktop/tts_out/ に保存
  tts.py -f 原稿.txt -o out.wav            ファイルから読む
  tts.py "..." --style Happy               感情を付けたいとき(Style-BERT-VITS2。本人の声ではない女性話者)
  tts.py "..." --engine irodori            Irodori(本人の声。比較用)
  tts.py --setup                           Windowsへ実行スクリプトを配置(初回/更新時)

使い分け(本人の聴取に基づく):
  既定 = Qwen3-TTS + 本人の声(voices/my.wav + my.txt 書き起こし)。家族の評価でIrodoriより良かった(2026-12-13)。
  感情的に読ませたい = --style (Neutral/Happy/Sad/Angry/Fear/Surprise/Disgust, --weight で強さ)。声は本人ではない。
  Irodori = 比較用に残してある。

Windowsが止まっていれば起こし、自分が起こした場合は終了後に落とす(--keep で落とさない)。
"""
import argparse, json, subprocess, sys, time, uuid, datetime, shlex
from pathlib import Path

HERE = Path(__file__).resolve().parent
POWER = HERE.parent / "windows_power" / "win_power.sh"
HOST = "win-home"
WIN_JOBS = "D:/tts/jobs"


def sh(cmd, check=True, **kw):
    return subprocess.run(cmd, check=check, text=True, **kw)


def host_up():
    for h in ("win-home", "win-ts"):
        r = subprocess.run(["ssh", "-o", "ConnectTimeout=4", "-o", "BatchMode=yes", h, "hostname"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return h
    return None


def scp(src, dst):
    sh(["scp", "-q", "-o", "BatchMode=yes", str(src), str(dst)])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", nargs="?")
    ap.add_argument("-f", "--file")
    ap.add_argument("-o", "--out")
    ap.add_argument("--engine", choices=["irodori", "qwen", "sbv2"])
    ap.add_argument("--voice", default="v1", help="voices/<name>.wav(+<name>.txt)。既定 v1(A1録音、家族評価で最も近い)")
    ap.add_argument("--style", help="Style-BERT-VITS2のスタイル。指定するとsbv2になる")
    ap.add_argument("--weight", type=float, default=1.0, help="スタイルの強さ(既定1.0、大きいほど強い)")
    ap.add_argument("--keep", action="store_true", help="終了後にWindowsを落とさない")
    ap.add_argument("--setup", action="store_true")
    a = ap.parse_args()

    started = False
    h = host_up()
    if not h:
        print("Windowsを起こします…", flush=True)
        sh([str(POWER), "wake"])
        started = True
        h = host_up()
        if not h:
            sys.exit("NG: sshがつながりません")

    if a.setup:
        for f in (HERE / "win").iterdir():
            dst = f"D:/tts/{f.name}"
            scp(f, f"{h}:{dst}")
        print("配置しました: D:\\tts\\{common_job,qwen_job,sbv2_job}.py / run_job.ps1")
        if started and not a.keep:
            sh([str(POWER), "shutdown"], check=False)
        return

    text = Path(a.file).read_text(encoding="utf-8").strip() if a.file else (a.text or "").strip()
    if not text:
        sys.exit("読ませる文がありません")
    engine = a.engine or ("sbv2" if a.style else "qwen")
    jid = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:4]
    wdir = f"D:/tts/jobs/{jid}"
    wout = f"{wdir}/out.wav"
    job = {"engine": engine, "text": text, "out": wout.replace("/", "\\")}
    ref = HERE / "voices" / f"{a.voice}.wav"
    if engine in ("irodori", "qwen"):
        if not ref.exists():
            sys.exit(f"参照音声がありません: {ref}")
        job["ref"] = f"{wdir}/ref.wav".replace("/", "\\")
        txt = HERE / "voices" / f"{a.voice}.txt"
        if engine == "qwen" and txt.exists():
            job["ref_text"] = txt.read_text(encoding="utf-8").strip()
    if engine == "sbv2":
        job["style"] = a.style or "Neutral"
        job["style_weight"] = a.weight

    tmp = HERE / f".job_{jid}.json"
    tmp.write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
    try:
        sh(["ssh", "-o", "BatchMode=yes", h, f'mkdir "{wdir.replace("/", chr(92))}"'], capture_output=True)
        scp(tmp, f"{h}:{wdir}/job.json")
        if "ref" in job:
            scp(ref, f"{h}:{wdir}/ref.wav")
    finally:
        tmp.unlink(missing_ok=True)

    print(f"生成中 ({engine}{' / ' + job['style'] if engine == 'sbv2' else ''}) …", flush=True)
    t = time.time()
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ServerAliveInterval=30", h,
                        f'powershell -NoProfile -ExecutionPolicy Bypass -File D:\\tts\\run_job.ps1 -Job {jid}'],
                       capture_output=True)
    log = r.stdout.decode("cp932", "replace") + r.stderr.decode("cp932", "replace")
    ok = "RESULT_OK" in log

    out = Path(a.out).expanduser() if a.out else Path.home() / "Desktop" / "tts_out" / f"{datetime.datetime.now():%Y%m%d_%H%M%S}_{engine}.wav"
    if ok:
        out.parent.mkdir(parents=True, exist_ok=True)
        scp(f"{h}:{wout}", out)
        print(f"OK {time.time()-t:.0f}秒 → {out}")
    else:
        print(log[-2500:])
        print("NG: 生成に失敗しました")

    if started and not a.keep:
        sh([str(POWER), "shutdown"], check=False)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
