#!/usr/bin/env python3
"""Claude Codeの作業を Obsidian(memory vault) のデイリーノートに「タスク(セッション)ごと」にまとめて記録する。個人Mac・会社Mac共通。
  prompt   : UserPromptSubmit hook から。そのセッションのタスク見出しの下に依頼を1行追記（初回は見出しも作る）
  stop     : Stop hook から。応答の要約を同タスクの下に追記し、見出しをAIタイトルに更新。当日の作業記録も更新
  backfill : ~/.claude/projects/*/*.jsonl の過去ログから機種別ログを全再生成（冪等）
  worklog  : memory/work_status/*.md から「作業記録」を全日分再生成（冪等。個人Macで実行）

記録先:
  <vault>/Daily/ClaudeLog/YYYY/MM/YYYY-MM-DD_<個人Mac|会社Mac>.md  … 機種別(Dropbox競合回避)。#### 🗂 タスク名 の下にログ
  <vault>/Daily/ClaudeLog/YYYY/MM/YYYY-MM-DD_作業記録.md            … work_status由来のタスク別記録（機種共通）
  <vault>/Daily/YYYY/MM/YYYY-MM-DD.md の「## Claude Code ログ」から ![[...]] で埋め込む
"""
import sys, json, os, re, glob, socket, datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parents[2] / "project-memory" / "memory"
DAILY = VAULT / "Daily"
LOGDIR = DAILY / "ClaudeLog"
TEMPLATE = VAULT / "Templates" / "デイリーノート.md"
HEAD = "## Claude Code ログ"
MACHINE = "会社Mac" if socket.gethostname().lower().startswith(("d14461", "dentsu")) or "dentsuDropbox" in str(VAULT) else "個人Mac"
WORKLOG = "作業記録"
EMBED_NAMES = [WORKLOG, "個人Mac", "会社Mac"]

def one_line(s, n=110):
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[#*`]+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n] + ("…" if len(s) > n else "")

def fmt(pr, n=110):
    return ("🤖 " if pr.startswith("あなたは") else "") + one_line(pr, n)

def ds_of(day): return day.strftime("%Y-%m-%d")
def logfile(day, name=None):
    return LOGDIR / day.strftime("%Y/%m") / f"{ds_of(day)}_{name or MACHINE}.md"

def ensure_note(day):
    ds = ds_of(day)
    p = DAILY / day.strftime("%Y/%m") / f"{ds}.md"
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        t = TEMPLATE.read_text(encoding="utf-8") if TEMPLATE.exists() else f"{HEAD}\n"
        t = re.sub(r"\{\{date:([^}]+)\}\}", lambda m: day.strftime(m.group(1).replace("YYYY","%Y").replace("MM","%m").replace("DD","%d")), t)
        p.write_text(t.replace("{{title}}", ds), encoding="utf-8")
    s = p.read_text(encoding="utf-8")
    missing = [n for n in EMBED_NAMES if f"![[{ds}_{n}]]" not in s]
    if missing:
        if HEAD not in s:
            s = s.rstrip("\n") + f"\n\n{HEAD}\n"
        head, rest = s.split(HEAD, 1)
        m = re.search(r"\n## ", rest)
        sec, tail = (rest[:m.start()], rest[m.start():]) if m else (rest, "")
        sec = re.sub(r"<!--.*?-->\n?", "", sec, flags=re.S)
        sec = sec.rstrip("\n") + "\n" + "".join(f"![[{ds}_{n}]]\n" for n in missing)
        p.write_text(head + HEAD + sec + ("\n" + tail.lstrip("\n") if tail else ""), encoding="utf-8")

# ---------- transcript helpers ----------
def text_of(e):
    c = (e.get("message") or {}).get("content")
    return c if isinstance(c, str) else "".join(b.get("text", "") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text")

SKIP = ("<local-command", "<system-reminder", "Caveat:", "[Request interrupted", "<command-name>/clear", "<task-notification")

def real_prompt(e):
    if e.get("type") != "user" or e.get("isSidechain") or e.get("isMeta"): return None
    c = (e.get("message") or {}).get("content")
    if not isinstance(c, str):
        if isinstance(c, list) and all(isinstance(b, dict) and b.get("type") == "text" for b in c):
            c = "".join(b.get("text", "") for b in c)
        else:
            return None
    c = c.strip()
    return None if (not c or c.startswith(SKIP)) else c

def scan_transcript(path):
    """(最後のAI応答テキスト, 最後のai-title)"""
    last, title = "", ""
    try:
        for line in open(path, encoding="utf-8", errors="replace"):
            if '"ai-title"' in line:
                try: title = json.loads(line).get("aiTitle") or title
                except Exception: pass
            elif '"assistant"' in line:
                try: e = json.loads(line)
                except Exception: continue
                if e.get("type") == "assistant" and not e.get("isSidechain"):
                    t = text_of(e)
                    if t.strip(): last = t
    except Exception:
        pass
    return last, title

# ---------- 機種別ログ(タスク=セッション単位) ----------
def sid_mark(sid): return f"<!--sid:{sid[:8]}-->"
def block_head(title, sid): return f"#### 🗂 {title} {sid_mark(sid)}"

def add_to_task(day, sid, title, lines, new_title=None):
    p = logfile(day)
    p.parent.mkdir(parents=True, exist_ok=True)
    L = p.read_text(encoding="utf-8").split("\n") if p.exists() else [f"### {MACHINE}"]
    L = [x for x in L]
    while L and L[-1] == "": L.pop()
    mark = sid_mark(sid)
    idx = next((i for i, x in enumerate(L) if x.startswith("#### ") and mark in x), None)
    if idx is None:
        L += ["", block_head(title, sid)] + lines
    else:
        if new_title: L[idx] = block_head(new_title, sid)
        end = next((i for i in range(idx + 1, len(L)) if L[i].startswith("#### ")), len(L))
        while end > idx + 1 and L[end - 1] == "": end -= 1
        L[end:end] = lines
    p.write_text("\n".join(L) + "\n", encoding="utf-8")

def backfill():
    days = {}  # date -> sid -> {"title","items"}
    for f in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
        sid_f = os.path.basename(f)[:-6]
        title = ""; cur = None; sess = {}
        def flush():
            if cur: sess.setdefault(cur[0].date(), []).append(cur)
        for line in open(f, encoding="utf-8", errors="replace"):
            if '"ai-title"' in line:
                try: title = json.loads(line).get("aiTitle") or title
                except Exception: pass
                continue
            if '"type":"user"' not in line and '"type": "user"' not in line and '"type":"assistant"' not in line and '"type": "assistant"' not in line:
                continue
            try: e = json.loads(line)
            except Exception: continue
            if e.get("isSidechain"): continue
            pr = real_prompt(e)
            if pr is not None:
                flush()
                try: ts = datetime.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).astimezone().replace(tzinfo=None)
                except Exception: cur = None; continue
                cur = [ts, os.path.basename((e.get("cwd") or "").rstrip("/")) or "-", fmt(pr), ""]
            elif cur and e.get("type") == "assistant":
                t = text_of(e)
                if t.strip(): cur[3] = one_line(t, 160)
        flush()
        for day, items in sess.items():
            items.sort(key=lambda x: x[0])
            days.setdefault(day, {})[sid_f] = {"title": title or fmt(items[0][2], 40), "items": items}
    for day, sessions in sorted(days.items()):
        out = [f"### {MACHINE}"]
        for sid, s in sorted(sessions.items(), key=lambda kv: kv[1]["items"][0][0]):
            out += ["", block_head(s["title"], sid)]
            for ts, proj, pr, res in s["items"]:
                out.append(f"- {ts:%H:%M} `{proj}` {pr}")
                if res: out.append(f"    - ✔ {res}")
        d = datetime.datetime.combine(day, datetime.time())
        p = logfile(d); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(out) + "\n", encoding="utf-8")
        ensure_note(d)
    print(f"{MACHINE}: {len(days)}日分 / {sum(len(s['items']) for v in days.values() for s in v.values())}件 / {sum(len(v) for v in days.values())}タスク")

# ---------- 作業記録 (work_status由来) ----------
DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
def worklog(only=None):
    WS = VAULT / "work_status"
    per_day = {}
    for f in sorted(WS.glob("*.md")):
        m = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", f.name)
        fday = f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else datetime.date.fromtimestamp(f.stat().st_mtime).isoformat()
        cur_day, main_title, entry = fday, "", None
        def flush():
            if entry and entry["lines"]: per_day.setdefault(entry["day"], []).append(entry)
        for line in f.read_text(encoding="utf-8", errors="replace").split("\n"):
            if line.startswith("## "):
                flush()
                h = line[3:].strip()
                dm = DATE_RE.search(h)
                if dm: cur_day = dm.group(0)
                is_main = bool(re.match(r"\[?\d{4}-\d{2}-\d{2}", h))
                t = re.sub(r"^\[\s*[\d\-T: ]+\]\s*", "", h).strip() or f.stem
                if is_main: main_title = t
                elif main_title: t = f"{main_title} › {t}"
                entry = {"day": cur_day, "title": one_line(t, 90), "status": "", "lines": []}
            elif entry is not None:
                if line.startswith("Status:"): entry["status"] = line.split(":", 1)[1].strip()
                elif line.strip(): entry["lines"].append(re.sub(r"^#+\s*", "**", line) if line.startswith("#") else line)
        flush()
    n = 0
    for ds, entries in sorted(per_day.items()):
        if only and ds != only: continue
        try: d = datetime.datetime.strptime(ds, "%Y-%m-%d")
        except Exception: continue
        out = ["### 作業記録（work_status）"]
        for e in entries:
            st = {"done": "✅", "in_progress": "🔄"}.get(e["status"], "")
            out += ["", f"#### 📌 {e['title']} {st}".rstrip()] + [l if l.lstrip().startswith(("-", "*", "1", "2", "3", "4", "5", "6", "7", "8", "9", ">", "|", "`")) else f"- {l}" for l in e["lines"]]
        p = logfile(d, WORKLOG); p.parent.mkdir(parents=True, exist_ok=True)
        new = "\n".join(out) + "\n"
        if not p.exists() or p.read_text(encoding="utf-8") != new:
            p.write_text(new, encoding="utf-8")
        ensure_note(d); n += 1
    print(f"作業記録: {n}日分 / {sum(len(v) for v in per_day.values())}タスク")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    if mode == "backfill": return backfill()
    if mode == "worklog": return worklog()
    d = json.load(sys.stdin)
    now = datetime.datetime.now()
    ensure_note(now)
    sid = d.get("session_id") or "unknown0"
    proj = os.path.basename((d.get("cwd") or "").rstrip("/")) or "-"
    hm = now.strftime("%H:%M")
    if mode == "prompt":
        pr = real_prompt({"type": "user", "message": {"content": d.get("prompt", "")}})
        if pr: add_to_task(now, sid, fmt(pr, 40), [f"- {hm} `{proj}` {fmt(pr)}"])
    else:
        last, title = scan_transcript(d.get("transcript_path", ""))
        t = one_line(last, 160)
        if t: add_to_task(now, sid, title or "(無題)", [f"    - ✔ {hm} {t}"], new_title=title or None)
        worklog(only=ds_of(now))

try:
    main()
except Exception:
    if len(sys.argv) > 1 and sys.argv[1] in ("backfill", "worklog"): raise
