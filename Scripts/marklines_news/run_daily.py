#!/usr/bin/env python3
"""マークラインズ自動車ニュース日次: 取得→選別→原文転載docx(日本語版+英語/中国語原文版)→(任意)SharePoint→(任意)土門さんTeams。
使い方: run_daily.py [--date YYYYMMDD] [--out DIR] [--no-fetch] [--upload] [--teams] [--teams-to 宛先] [--force] [--dry]
docxの日付=実行日。直近3日の未使用記事を候補にする(月曜は金〜日分)。使用済みIDは state/used_ids.json。
"""
import time, argparse, json, os, re, subprocess, sys, datetime, concurrent.futures as cf, copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "dify_llm")); sys.path.insert(0, os.path.join(HERE, "..", "notify"))
from dify_llm import call
from teams_notify import notify
RAW = os.path.expanduser("~/MarklinesNews/raw"); STATE = os.path.join(HERE, "state"); os.makedirs(STATE, exist_ok=True)
DEFAULT_OUT = os.path.expanduser("~/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/06_自動車担当社ポータル/02_日次ニュース出力")
JOB = "自動車ニュース"
SECS = ["＜日本＞", "＜中国＞", "＜APAC (中国以外)＞", "＜アメリカス、EMEA＞"]
KEY = {"日本": SECS[0], "中国": SECS[1], "APAC": SECS[2], "米欧": SECS[3]}
def log(m): print(f"[{datetime.datetime.now():%H:%M:%S}] {m}", flush=True)
def llm(prompt, system, tries=4):
    for k in range(tries):
        try: return call(prompt, system=system, model="sonnet", timeout=300)
        except BaseException as e: log(f"dify retry {k+1}: {e}"); time.sleep(20 * (k + 1))
    raise RuntimeError("Dify失敗")
def load_candidates(today, used):
    out = []
    for i in range(0, 4):
        d = (datetime.datetime.strptime(today, "%Y%m%d") - datetime.timedelta(days=i)).strftime("%Y%m%d")
        f = os.path.join(RAW, d + ".jsonl")
        if os.path.exists(f):
            for l in open(f):
                j = json.loads(l)
                if j["id"] not in used: out.append(j)
    return out
def select(cands):
    pol = open(os.path.join(HERE, "policy.md")).read()
    lines = "\n".join(f"{c['id']}\t{c['title']}\t[{','.join(c.get('nations', []))[:30]}]\t{c['body'][:90].replace(chr(10),' ')}" for c in cands)
    mx = 13 if datetime.date.today().weekday() == 0 else 11
    p = (f"次の候補記事({len(cands)}件、id/タイトル/国/冒頭)から掲載する記事を選び、JSONだけを出力してください。\n"
         '形式: [{"id":"…","sec":"日本|中国|APAC|米欧"}, …]  掲載順は各セクション内で重要度順。説明文は不要。' + f'最大{mx}本(目安は9〜11本)。\n\n' + lines)
    r = llm(p, pol)
    m = re.search(r"\[.*\]", r, re.S); sel = json.loads(m.group(0))
    ids = {c["id"] for c in cands}
    return [s for s in sel if s["id"] in ids and s["sec"] in KEY][:mx]
def clean_ja(body):
    """日本語本文: 先頭の日付行・タグ行(最初の空行まで)を除き、段落を残す。出典の「○○をみる」は実績どおり「○○より」にする。"""
    L = [l.strip() for l in body.split("\n")]
    if "" in L[:12]: L = L[L.index("") + 1:]
    out = [re.sub(r"のリリースをみる$", "のリリースより", l) for l in L if l]
    return out
def lang_paras(v):
    """英語/中国語版: lines=[地域,(地域2),タイトル,日付,タグ…,'',本文…]。"""
    L = v["lines"]
    i = next((k for k, l in enumerate(L) if l == "" and k >= 3), None)
    if i is None: return None, []
    di = next((k for k, l in enumerate(L[:10]) if re.match(r"^(\d{4}年\d{1,2}月\d{1,2}日|[A-Z][a-z]{2} \d{1,2}, \d{4})", l)), None)
    title = L[di - 1] if di else max(L[:3], key=len)
    body = []
    for l in L[i:]:
        if re.match(r"^(相关|Related|関連)", l): break
        if l: body.append(l)
    return title, body
def fetch_lang(items):
    keys = [("cn:" if i["sec"] == SECS[1] else "en:") + i["id"] for i in items if i["sec"] != SECS[0]]
    if not keys: return {}
    p = subprocess.run(["node", os.path.join(HERE, "fetch_lang.js")] + keys, capture_output=True, text=True, timeout=900)
    if p.returncode: raise RuntimeError("英/中版取得失敗: " + (p.stdout + p.stderr)[-300:])
    return json.loads(p.stdout.strip().splitlines()[-1])
SEP = "―" * 22
EN_SECS = {SECS[1]: "＜China＞", SECS[2]: "＜APAC (Except for China)＞", SECS[3]: "＜Americas, EMEA＞"}
def build_docx(path, today, items):
    import docx
    d = docx.Document(os.path.join(HERE, "template.docx"))
    body = d.element.body
    for el in list(body):
        if not el.tag.endswith("sectPr"): body.remove(el)
    def P(t=""): d.add_paragraph(t)
    by = {s: [i for i in items if i["sec"] == s] for s in SECS}
    P("ニュースラインナップ")
    for s in SECS:
        if by[s]: P(s); [P(i["title"]) for i in by[s]]
    P(SEP); P()
    for s in SECS:
        if by[s]:
            P(s)
            for i in by[s]:
                P(i["title"]); [P(l) for l in i["ja"]]; P()
    P(SEP)
    P("News Line-up")
    for s in SECS[1:]:
        g = [i for i in by[s] if i.get("alt_title")]
        if g: P(EN_SECS[s]); [P(i["alt_title"]) for i in g]
    P(SEP); P()
    for s in SECS[1:]:
        g = [i for i in by[s] if i.get("alt_title")]
        if g:
            P(EN_SECS[s])
            for i in g:
                P(i["alt_title"]); [P(l) for l in i["alt"]]; P()
    d.save(path)
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--date"); ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--no-fetch", action="store_true"); ap.add_argument("--upload", action="store_true")
    ap.add_argument("--teams", action="store_true"); ap.add_argument("--reselect", action="store_true"); ap.add_argument("--teams-to", default=os.environ.get("MLN_TEAMS_TO", "自動車担当者ニュース(AI配信)")); ap.add_argument("--force", action="store_true"); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(); today = a.date or datetime.date.today().strftime("%Y%m%d")
    os.makedirs(a.out, exist_ok=True); out = os.path.join(a.out, f"{today} APAC 自動車ニュース.docx")
    if os.path.exists(out) and not a.force: log("既に作成済み: " + out); return 0
    try:
        if not a.no_fetch:
            p = subprocess.run(["node", os.path.join(HERE, "fetch.js"), "--days", "6"], capture_output=True, text=True, timeout=1500)
            log(p.stdout[-400:])
            if p.returncode: raise RuntimeError("取得失敗: " + (p.stdout + p.stderr)[-300:])
        uf = os.path.join(STATE, "used_ids.json"); used = set(json.load(open(uf))) if os.path.exists(uf) else set()
        cands = load_candidates(today, used)
        if len(cands) < 5: raise RuntimeError(f"候補記事が少ない({len(cands)}件)。ログイン切れの可能性")
        log(f"候補 {len(cands)}件")
        cf_ = os.path.join(STATE, f"sel_{today}.json")   # 選別結果キャッシュ(再実行でDifyを待たない)
        if os.path.exists(cf_) and not a.reselect: sel = json.load(open(cf_))
        else: sel = select(cands); json.dump(sel, open(cf_, "w"), ensure_ascii=False)
        log(f"選別 {len(sel)}件")
        byid = {c["id"]: c for c in cands}
        items = [{**s, "sec": KEY[s["sec"]], "title": byid[s["id"]]["title"], "c": byid[s["id"]]} for s in sel]
        for i in items: i["ja"] = clean_ja(i["c"]["body"])
        lg = fetch_lang(items)
        for i in items:
            v = lg.get(("cn:" if i["sec"] == SECS[1] else "en:") + i["id"])
            if v:
                i["alt_title"], i["alt"] = lang_paras(v)
        if a.dry: [print(i["sec"], i["title"], "| alt:", bool(i.get("alt_title"))) for i in items]; return 0
        build_docx(out, today, items); log("作成 " + out)
        json.dump(sorted(used | {c["id"] for c in cands}), open(uf, "w"))  # 選外も含め使用済み(翌日に持ち越さない)
        if a.upload:
            r = subprocess.run(["node", os.path.join(HERE, "upload.js"), out], capture_output=True, text=True)
            if r.returncode: raise RuntimeError("SharePoint失敗: " + (r.stdout + r.stderr)[-300:])
        extra = ""
        if a.teams:
            files = [out]; warn = ""
            msg = os.path.join(STATE, f"msg_{today}.txt")
            import post_builder as pb, make_post as mp
            open(msg, "w").write(open(os.path.join(HERE, "teams_msg.txt")).read().replace("{SUBJECT}", pb.subject(today)))
            args = []
            try: mp.make(today, items); args = [f"--html={os.path.join(STATE, 'post_' + today + '.html')}"]   # チャンネル投稿用の本文(前任者と同形式)
            except BaseException as e: warn += f"\n投稿用本文の生成に失敗(本文なしで送信): {str(e)[:200]}"; log("post失敗 " + str(e))
            try:
                fr = subprocess.run([next((p for p in ("/usr/local/bin/python3", "/Library/Frameworks/Python.framework/Versions/3.14/bin/python3") if os.path.exists(p)), sys.executable), os.path.join(HERE, "..", "marklines_flash", "run_flash.py"), today], capture_output=True, text=True, timeout=1200)
                if fr.returncode: raise RuntimeError((fr.stdout + fr.stderr)[-200:])
                files += fr.stdout.strip().split("\n")[-2:]
            except BaseException as e: warn += f"\n新車販売速報Excelの生成に失敗(添付なしで送信): {str(e)[:200]}"; log("flash失敗 " + str(e))
            r = subprocess.run(["node", os.path.join(HERE, "teams_deliver.js"), "--send", *args, a.teams_to, msg, *files], capture_output=True, text=True, timeout=600, env={**os.environ, "TEAMS_PORT": os.environ.get("MLN_TEAMS_PORT", "9229")})  # 送信元=aicon(9229)
            log(r.stdout[-500:])
            if r.returncode: raise RuntimeError("Teams送信失敗(docxは作成済み): " + (r.stdout + r.stderr)[-300:])
            extra = f"\nAICONから「{a.teams_to}」へ送信済み(docx+速報Excel+投稿用本文)" + warn
        notify("OK", JOB, f"{len(items)}本を作成", detail=f"候補{len(cands)}件→掲載{len(items)}本\n{out}" + ("\nSharePointにも格納" if a.upload else "\nSharePoint未格納") + extra)
    except BaseException as e:
        notify("ERROR", JOB, "作成に失敗", detail=str(e)[:600]); log("ERROR " + str(e)); return 1
    return 0
if __name__ == "__main__": sys.exit(main())
