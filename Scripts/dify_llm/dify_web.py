#!/usr/bin/env python3
"""会社Difyでウェブリサーチ(検索+出典つきの回答)。
  dify_web.py "調べたいこと"                 # 既定=gpt(GPT-5.6 terra のウェブ検索)
  dify_web.py -m gemini "調べたいこと"       # Gemini(Google検索)。速いがURLの捏造が出やすい
  dify_web.py -m both -o out.md "調べたいこと"  # 両方に聞いて突き合わせる
キーは ~/.config/dify_llm/web_gemini.key, web_gpt.key。
末尾の【リンク確認】で開けないURLは根拠にしない。数字・固有名詞も誤りうるので、成果物に使う前に出典を開いて確かめる。
"""
import argparse, concurrent.futures, datetime, json, os, re, subprocess, tempfile
from dify_llm import BASE

SYSTEM = """あなたはリサーチ担当。今日は{today}。必ずウェブ検索をしてから答える。
- 「直近」「最新」は今日を基準にする。あなたの記憶にある年が最新だと思い込まず、まず今年の年月を入れて検索し、それより新しい発表がないか確かめてから答える。
- 事実ごとに、実際に参照したページのURLと、そのページの発行日(分かる範囲)を付ける。
- URLは検索で実際に開けたものだけを書く。思い出して組み立てない。無ければ「出典未確認」と書く。
- 一次情報(公式発表・統計・当事者のサイト)を優先する。
- 確認できなかったことは「確認できず」と書く。推測は推測と明記する。
- 前置きは書かず、簡潔に日本語で答える。"""


REDIRECT = re.compile(r"https://vertexaisearch\.cloud\.google\.com/grounding-api-redirect/[\w=-]+")


def _proxy():
    """会社MacはPAC経由でないと外部サイトに出られないので、PACからプロキシを拾う。無ければ直接。"""
    if os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY"):
        return []
    try:
        conf = subprocess.run(["scutil", "--proxy"], capture_output=True, text=True).stdout
        pac = re.search(r"ProxyAutoConfigURLString : (\S+)", conf)
        if pac:
            body = subprocess.run(["curl", "-sS", "--max-time", "10", pac.group(1)], capture_output=True, text=True).stdout
            m = re.search(r"PROXY ([\w.-]+:\d+)", body)
            if m:
                return ["-x", "http://" + m.group(1)]
    except OSError:
        pass
    return []


def _curl_info(url, fmt, proxy, follow=False):
    p = subprocess.run(["curl", "-sS", *proxy, *(["-L"] if follow else []), "-A", "Mozilla/5.0", "-o", os.devnull,
                        "--max-time", "20", "-w", fmt, "--", url], capture_output=True, text=True)
    return p.stdout.strip()


def tidy(text):
    """Geminiの転送URLを実URLに直し、本文のURLが実在するかを確かめて末尾に付ける。"""
    proxy = _proxy()
    text = re.sub(r"<li><a href='([^']+)'>([^<]*)</a></li>", r"- \2 \1", text)
    text = re.sub(r"</?ol>\n?", "", text)
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        redirects = sorted(set(REDIRECT.findall(text)), key=len, reverse=True)
        for old, new in zip(redirects, ex.map(lambda u: _curl_info(u, "%{redirect_url}", proxy), redirects)):
            text = text.replace(old, new or "(転送先を取得できず)")
        urls = sorted(set(re.findall(r"https?://[A-Za-z0-9\-._~:/?#@!$&*+,;=%]+", text)))
        urls = sorted({u.rstrip(".,:;") for u in urls})
        codes = list(ex.map(lambda u: _curl_info(u, "%{http_code}", proxy, follow=True), urls))
    bad = [f"- {c} {u}" for u, c in zip(urls, codes) if c != "200"]
    note = f"\n\n【リンク確認】{len(urls)}件中 開けた{len(urls) - len(bad)}件"
    if bad:
        note += "。開けなかったURL(404は存在しない可能性が高い。403/000は自動取得の拒否もある):\n" + "\n".join(bad)
    return text + note


def research(question, model="gpt", timeout=600):
    key = open(os.path.expanduser(f"~/.config/dify_llm/web_{model}.key")).read().strip()
    body = json.dumps({"inputs": {"system": SYSTEM.format(today=datetime.date.today()), "prompt": question},
                       "response_mode": "streaming", "user": "claude-code"}).encode()
    # 検索は時間がかかるのでstreaming(blockingは途中で切られる)。curlは会社Macのプロキシ証明書に対応できる
    with tempfile.NamedTemporaryFile("w") as h:
        h.write(f"Authorization: Bearer {key}\nContent-Type: application/json\n"); h.flush()
        p = subprocess.run(["curl", "-sS", "-N", "--max-time", str(timeout), "-H", "@" + h.name,
                            "--data-binary", "@-", BASE + "/workflows/run"], input=body, capture_output=True)
    out = p.stdout.decode(errors="replace")
    for line in out.splitlines():
        if line.startswith("data: "):
            e = json.loads(line[6:])
            if e.get("event") == "workflow_finished":
                d = e["data"]
                if d.get("status") != "succeeded":
                    raise RuntimeError(str(d.get("error"))[:800])
                return tidy(d["outputs"]["text"])
    raise RuntimeError("回答が返りませんでした: " + (p.stderr.decode() or out)[-800:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("question")
    ap.add_argument("-m", "--model", choices=["gemini", "gpt", "both"], default="gpt")
    ap.add_argument("-o", "--out", help="回答を保存するファイル(画面には文字数だけ出す)")
    a = ap.parse_args()
    models = ["gemini", "gpt"] if a.model == "both" else [a.model]
    with concurrent.futures.ThreadPoolExecutor() as ex:
        jobs = {m: ex.submit(research, a.question, m) for m in models}
    parts, failed = [], 0
    for m, j in jobs.items():
        try:
            text = j.result()
        except Exception as e:
            text, failed = f"失敗: {e}", failed + 1
        parts.append(f"## {m}\n{text}" if len(models) > 1 else text)
    result = "\n\n".join(parts)
    if a.out:
        with open(a.out, "w") as f:
            f.write(result)
        print(f"{a.out} ({len(result)}字, 失敗{failed})")
    else:
        print(result)
    raise SystemExit(1 if failed == len(models) else 0)


if __name__ == "__main__":
    main()
