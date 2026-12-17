#!/usr/bin/env python3
"""個人Macのrelay inbox監視。新しい Status: pending を見つけたらTeamsへ[WAIT]通知するだけ(自動実行はしない)。"""
import os, re, json, sys
ROOT = os.path.expanduser("~/ICPTokyo2022 Dropbox/中村正樹/.claude-sync")
sys.path.insert(0, f"{ROOT}/Scripts/notify")
from teams_notify import notify
INBOX = f"{ROOT}/claude_relay/personal_mac_inbox.md"
DIRECT = f"{ROOT}/claude_relay/direct/personal_mac/pending"
STATE = os.path.expanduser("~/.claude-state/relay_watch.json")

def hydrate():
    # Dropboxのオンライン専用(0バイト)なら取得を促す
    try:
        if os.path.getsize(INBOX) == 0:
            import subprocess, time
            subprocess.run(["open", "-g", INBOX], timeout=20)
            time.sleep(10)
    except Exception:
        pass

def pending():
    hydrate()
    found = {}
    try:
        txt = open(INBOX, encoding="utf-8").read()
    except OSError:
        txt = ""
    for blk in re.split(r"(?m)^(?=## \[)", txt):
        m = re.match(r"## \[([^\]]+)\] (task-\d+)\s*[—-]\s*(.*)", blk)
        if m and re.search(r"(?m)^Status:\s*pending\b", blk):
            found[m.group(2)] = m.group(3).strip()
    if os.path.isdir(DIRECT):
        for f in os.listdir(DIRECT):
            if f.endswith(".md") and not f.endswith(".result.md"):
                found["direct:" + f] = f
    dec = f"{ROOT}/claude_relay/approvals/decided"
    if os.path.isdir(dec):
        for f in os.listdir(dec):
            if f.startswith("appr-") and f.endswith(".md"):
                if os.path.getsize(os.path.join(dec, f)) == 0:
                    import subprocess
                    subprocess.run(["open", "-g", os.path.join(dec, f)], timeout=20)
                found["decided:" + f + ":" + str(int(os.path.getmtime(os.path.join(dec, f))))] = "承認結果 " + f
    return found

try:
    seen = set(json.load(open(STATE)))
except Exception:
    seen = None
cur = pending()
new = {k: v for k, v in cur.items() if seen is not None and k not in seen}
if new:
    first = next(iter(new))
    notify("WAIT", "relay/承認新着", f"{len(new)}件 {first}", detail="\n".join(f"{k}: {v}" for k, v in new.items()) + "\n\n個人Macで「inbox確認して」と伝えてください。")
import subprocess
for k in new:
    if k.startswith("decided:"):
        f = f"{ROOT}/claude_relay/approvals/decided/" + k.split(":")[1]
        subprocess.Popen(["/usr/bin/python3", f"{ROOT}/Scripts/relay_watch/approval_runner.py", f],
                         start_new_session=True, stdout=open(os.path.expanduser("~/.claude-state/approval_runner.out"), "a"), stderr=subprocess.STDOUT)
os.makedirs(os.path.dirname(STATE), exist_ok=True)
json.dump(sorted(set(cur) | (seen or set())), open(STATE, "w"))
