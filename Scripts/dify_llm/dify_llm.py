#!/usr/bin/env python3
"""会社Dify(汎用LLMアプリ)を呼ぶCLI。Ollamaの代わりに軽作業を投げる用。
使い方:
  dify_llm.py "プロンプト"                      # 引数
  cat file.txt | dify_llm.py -s "要約して"       # stdinを本文、-sをsystem
  dify_llm.py -i photo.jpg "何が写っている?"     # 画像はSonnet(vision.key)。-iは最大5枚まで繰り返し可
  dify_llm.py -m haiku -s SYS -f in.txt   # -m省略時はsonnet
キーは ~/.config/dify_llm/<model>.key (Dropbox外、600)。Difyにログが残る点に注意。
"""
import argparse, json, os, subprocess, sys, tempfile, urllib.request, urllib.error
BASE = os.environ.get("DIFY_API_BASE", "https://api.dj-dify.dentsu.jp/v1")
def _curl(key, body, timeout):
    # キーはプロセス一覧に出ないよう、600の一時ファイルからヘッダーを読ませる
    with tempfile.NamedTemporaryFile("w") as h:
        h.write(f"Authorization: Bearer {key}\nContent-Type: application/json\n"); h.flush()
        p = subprocess.run(["curl", "-sS", "--max-time", str(timeout), "-H", "@" + h.name,
                            "--data-binary", "@-", BASE + "/workflows/run"], input=body, capture_output=True)
    if p.returncode:
        raise SystemExit("curl failed: " + p.stderr.decode()[:500])
    return json.loads(p.stdout)
def _upload(key, path, user, timeout):
    # HEIC等や大きい写真もそのまま渡せるよう、長辺2000pxのJPEGにしてから送る
    with tempfile.TemporaryDirectory() as d:
        jpg = os.path.join(d, "image.jpg")
        info = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout
        px = [int(l.split()[-1]) for l in info.splitlines() if "pixel" in l and l.split()[-1].isdigit()]
        if not px:
            raise SystemExit("画像を読めません: " + path)
        resize = ["-Z", "2000"] if max(px) > 2000 else []
        p = subprocess.run(["sips", "-s", "format", "jpeg", *resize, path, "--out", jpg], capture_output=True)
        if p.returncode or not os.path.exists(jpg):
            raise SystemExit("画像を変換できません: " + path)
        h = os.path.join(d, "header")
        with open(os.open(h, os.O_WRONLY | os.O_CREAT, 0o600), "w") as f:
            f.write(f"Authorization: Bearer {key}\n")
        p = subprocess.run(["curl", "-sS", "--max-time", str(timeout), "-H", "@" + h,
                            "-F", f"file=@{jpg};type=image/jpeg", "--form-string", "user=" + user,
                            BASE + "/files/upload"], capture_output=True)
    if p.returncode:
        raise SystemExit("curl failed: " + p.stderr.decode()[:500])
    r = json.loads(p.stdout)
    if "id" not in r:
        raise SystemExit("upload failed: " + json.dumps(r, ensure_ascii=False)[:500])
    return {"type": "image", "transfer_method": "local_file", "upload_file_id": r["id"]}
def call(prompt, system="", model="sonnet", user="claude-code", timeout=300, images=()):
    if images:
        if len(images) > 5:
            raise SystemExit("画像は1回5枚まで")
        if model != "sonnet":
            raise SystemExit("画像はsonnetのみ対応")
        model = "vision"
    key = open(os.path.expanduser(f"~/.config/dify_llm/{model}.key")).read().strip()
    inputs = {"system": system, "prompt": prompt}
    if images:
        inputs["images"] = [_upload(key, i, user, timeout) for i in images]
    body = json.dumps({"inputs": inputs,
                       "response_mode": "blocking", "user": user}).encode()
    req = urllib.request.Request(BASE + "/workflows/run", body,
        {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:500]}")
    except urllib.error.URLError as e:
        # 会社MacはプロキシのCAをPythonが検証できないため、キーチェーンを使うcurlで送る
        if "CERTIFICATE_VERIFY_FAILED" not in str(e):
            raise
        r = _curl(key, body, timeout)
    if "data" not in r:
        raise SystemExit("failed: " + json.dumps(r, ensure_ascii=False)[:500])
    d = r["data"]
    if d.get("status") != "succeeded":
        raise SystemExit("failed: " + str(d.get("error")))
    return d["outputs"]["text"]
if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("prompt", nargs="?", default="")
    a.add_argument("-s", "--system", default="")
    a.add_argument("-m", "--model", default="sonnet")
    a.add_argument("-f", "--file")
    a.add_argument("-i", "--image", action="append", default=[])
    a = a.parse_args()
    p = a.prompt
    if a.file: p = (p + "\n\n" if p else "") + open(a.file).read()
    elif not p and not sys.stdin.isatty(): p = (p + "\n\n" if p else "") + sys.stdin.read()
    if not p.strip(): raise SystemExit("prompt required")
    print(call(p, a.system, a.model, images=a.image))
