#!/usr/bin/env python3
"""山本高之さんからのパイプラインExcel(メール内SharePointリンク)を自動保存し、Teamsに報告する。
会社Mac(d14461)専用。launchd com.nakamura.pipelinesave から30分ごとに実行。
"""
import json, os, re, shutil, subprocess, sys, tempfile, datetime
HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "notify"))
from teams_notify import notify
EMAILS = f"{HOME}/OutlookExport/parsed_emails.jsonl"
STATE = f"{HERE}/state.json"
DEST = f"{HOME}/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBC_数字管理・業務管理(QBR)/パイプライン"
SENDER = "yamamoto.takayuki@dentsu.co.jp"
JOB = "パイプライン保存"
NODE_PATH = f"{HOME}/sharepoint-capture/node_modules"

def candidates():
    out = []
    for l in open(EMAILS, encoding="utf-8"):
        try: d = json.loads(l)
        except Exception: continue
        if (d.get("from") or "").lower() != SENDER: continue
        if d.get("folder") != "Inbox": continue
        if "パイプライン" not in (d.get("subject") or "") + (d.get("body") or ""): continue
        m = re.search(r"https://[\w.-]*sharepoint\.com/:x:/[^\s\]>)]+", d.get("body") or "")
        if m: out.append((d["message_id"], d["date"], d["subject"], m.group(0)))
    return out

def free_name(name):
    p = os.path.join(DEST, name)
    if not os.path.exists(p): return p
    base, ext = os.path.splitext(name)
    t = datetime.date.today().strftime("%Y%m%d")
    p = os.path.join(DEST, f"{base}_{t}{ext}"); n = 0
    while os.path.exists(p):
        n += 1; p = os.path.join(DEST, f"{base}_{t}_{n:02d}{ext}")
    return p

def main():
    first = not os.path.exists(STATE)
    state = json.load(open(STATE)) if not first else {"done": []}
    cands = candidates()
    if first:  # 初回は既存メールを処理済みにする(過去分は取得しない)
        state["done"] = [c[0] for c in cands]; json.dump(state, open(STATE, "w")); print("初期化", len(cands)); return
    for mid, date, subj, url in cands:
        if mid in state["done"]: continue
        tmp = tempfile.mkdtemp(prefix="pipeline_")
        r = subprocess.run(["node", f"{HERE}/download.js", url, tmp], capture_output=True, text=True,
                           env={**os.environ, "NODE_PATH": NODE_PATH}, timeout=180)
        files = [f for f in os.listdir(tmp) if f.endswith(".xlsx")]
        if r.returncode != 0 or not files:
            notify("WARN", JOB, "取得失敗", detail=f"件名: {subj}\n{r.stderr[-300:]}\n次回30分後に再試行します")
            shutil.rmtree(tmp, ignore_errors=True); continue
        same = os.path.join(DEST, files[0])
        if os.path.exists(same) and os.path.getsize(same) == os.path.getsize(os.path.join(tmp, files[0])):
            shutil.rmtree(tmp, ignore_errors=True); state["done"].append(mid); json.dump(state, open(STATE, "w")); continue  # 同一内容は保存済み
        dest = free_name(files[0]); shutil.move(os.path.join(tmp, files[0]), dest); shutil.rmtree(tmp, ignore_errors=True)
        state["done"].append(mid); json.dump(state, open(STATE, "w"))
        notify("OK", JOB, os.path.basename(dest), detail=f"山本高之さんのメール「{subj}」({date[:10]})から保存しました。\n保存先: パイプラインフォルダ")
main()
