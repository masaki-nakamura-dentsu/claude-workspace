#!/usr/bin/env python3
"""会社Difyで画像を生成・編集する(gemini-3.1-flash-image, 1K)。
  dify_image.py -o out.png "指示"
  dify_image.py -a 16:9 -o out.png "指示"          # -a: 16:9 1:1 9:16 4:3 3:4 (省略=Auto)
  dify_image.py -i ref.jpg -o out.png "編集指示"   # 参照画像は最大5枚
キーは ~/.config/dify_llm/image.key。参照画像の送信はsipsを使うためMac専用。
既存ファイルは上書きしない(_01, _02…を付ける)。
"""
import argparse, json, os, subprocess, urllib.parse
from dify_llm import BASE, _curl, _upload


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("-a", "--aspect", choices=["16:9", "1:1", "9:16", "4:3", "3:4"])
    ap.add_argument("-i", "--image", action="append", default=[])
    a = ap.parse_args()
    if len(a.image) > 5:
        raise SystemExit("参照画像は5枚まで")
    key = open(os.path.expanduser("~/.config/dify_llm/image.key")).read().strip()
    user = "claude-code"
    inputs = {"prompt": a.prompt}
    if a.aspect:
        inputs["aspect"] = a.aspect
    if a.image:
        inputs["images"] = [_upload(key, p, user, 300) for p in a.image]
    r = _curl(key, json.dumps({"inputs": inputs, "response_mode": "blocking", "user": user}).encode(), 300)
    data = r.get("data") or {}
    if data.get("status") != "succeeded":
        raise SystemExit("生成失敗: " + json.dumps(r, ensure_ascii=False)[:800])
    out = data.get("outputs") or {}
    files = out.get("files") or []
    if not files:
        raise SystemExit("画像が返りませんでした: " + str(out.get("text"))[:800])
    stem, ext = os.path.splitext(a.out)
    for f in files:
        url = urllib.parse.urljoin(BASE, f["url"])
        got = f.get("extension") or ext or ".png"
        path, n = stem + got, 0
        while os.path.exists(path):
            n += 1
            path = f"{stem}_{n:02d}{got}"
        subprocess.run(["curl", "-sSf", "--max-time", "120", "-o", path, url], check=True)
        print(path)


if __name__ == "__main__":
    main()
