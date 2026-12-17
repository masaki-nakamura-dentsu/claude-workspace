#!/usr/bin/env python3
"""承認済み(decided)の作業を、安全確認のうえ claude -p で無人実行する。
使い方: approval_runner.py <decided/appr-XXX.md> [--dry-run]
安全条件(すべて満たすときだけ実行): decision=approve / decided_byに中村 / 期限内 / pendingのaction=decidedのsummary /
pendingに `runner: headless` / 取り消し・不可逆操作(削除・送信・購入等)を含まない / 取り消し猶予3分後も approve のまま。"""
import os, re, sys, time, subprocess, datetime, shutil
ROOT = os.path.expanduser("~/ICPTokyo2022 Dropbox/中村正樹/.claude-sync")
sys.path.insert(0, f"{ROOT}/Scripts/notify")
from teams_notify import notify
AP = f"{ROOT}/claude_relay/approvals"
LOGD = os.path.expanduser("~/.claude-state/approval_runs"); os.makedirs(LOGD, exist_ok=True)
CLAUDE = "/Users/maxakisan/.npm-global/bin/claude"
DENY = re.compile(r"削除|消去|送信|返信|投稿|購入|支払|決済|振込|解約|申込|権限|共有|公開|rm\s|delete|send|purchase|payment|push|--force|drop\s|sudo", re.I)
GRACE = 180
ALLOWED = "Read,Write,Edit,Glob,Grep,Bash(python3:*),Bash(ls:*),Bash(cat:*),Bash(open:*),Bash(mkdir:*),Bash(cp:*),Bash(node:*)"
TASK_NO = lambda t: t.get("id", "?")

def parse(path):
    d = {}
    for ln in open(path, encoding="utf-8").read().splitlines():
        m = re.match(r"^([a-z_]+):\s*(.*)$", ln)
        if m: d[m.group(1)] = m.group(2).strip()
    return d

def hydrate(path):
    if os.path.exists(path) and os.path.getsize(path) == 0:
        subprocess.run(["open", "-g", path], timeout=20); time.sleep(8)

def stop(aid, why, level="WAIT"):
    notify(level, "承認実行", f"{aid} {why}"[:20], detail=f"{aid}: {why}")
    print(aid, "STOP:", why); sys.exit(0)

def succeeded(stdout):
    """終了コードが0でも、最後の行が RESULT: ok でなければ未完了とする。"""
    lines = [l.strip().strip("*`") for l in stdout.splitlines() if l.strip()]
    return bool(lines) and lines[-1] == "RESULT: ok"

def main():
    dec_path = sys.argv[1]; dry = "--dry-run" in sys.argv
    hydrate(dec_path); dec = parse(dec_path); aid = dec.get("id", os.path.basename(dec_path)[:-3])
    pend_path = f"{AP}/pending/{aid}.md"
    if not os.path.exists(pend_path): stop(aid, "pendingなし(処理済み?)", "INFO")
    hydrate(pend_path); pend = parse(pend_path)
    if dec.get("decision") != "approve": stop(aid, f"決定={dec.get('decision')}で実行せず", "INFO")
    if "中村" not in dec.get("decided_by", ""): stop(aid, "承認者が確認できず")
    if datetime.datetime.now() > datetime.datetime.fromisoformat(pend.get("expires", "1970-01-01T00:00")): stop(aid, "期限切れ")
    action = pend.get("action", "")
    if re.sub(r"\s", "", dec.get("summary", "")) != re.sub(r"\s", "", action): stop(aid, "要約がpendingと不一致")
    if pend.get("runner") != "headless": stop(aid, "対話セッションで実行が必要")
    if DENY.search(action + pend.get("impact", "")): stop(aid, "不可逆操作を含む→対話で実行")
    if dry: print("DRY-RUN OK: 全条件を通過"); return
    time.sleep(GRACE); hydrate(dec_path)
    if parse(dec_path).get("decision") != "approve": stop(aid, "猶予中に取り消し", "INFO")
    notify("INFO", "承認実行", f"{aid} 開始", detail=action)
    prompt = (f"承認済みの作業を実行する(承認ID {aid}、中村さんが携帯で承認済み)。\n作業内容: {action}\n"
              f"制約: 上記の範囲だけを行う。削除・外部送信・購入・権限変更・共有はしない。必要になったら実行せず理由を書いて終了。"
              f"コマンドは今のフォルダ(Dropboxのワークスペース直下)から1つずつ実行し、cdや&&でつながない。nodeはフルパスにせず node で呼ぶ。"
              f"終わったら結果を3行以内で要約して出力し、最後の行に、作業を全部終えて確認できたら RESULT: ok、一つでもできなければ RESULT: blocked とだけ書く。詳細: {pend_path}")
    log = f"{LOGD}/{aid}.log"
    # launchd起動ではPATHにnodeが無いため補う(末尾に足し、python3の解決は変えない)
    env = {**os.environ, "PATH": os.environ.get("PATH", "/usr/bin:/bin") + ":/opt/homebrew/bin:/usr/local/bin"}
    try:
        r = subprocess.run([CLAUDE, "-p", prompt, "--allowedTools", ALLOWED, "--permission-mode", "acceptEdits", "--max-turns", "40"],
                           capture_output=True, text=True, timeout=1800, cwd=os.path.dirname(ROOT), env=env)
        out = (r.stdout or "") + (r.stderr or ""); ok = r.returncode == 0 and succeeded(r.stdout or "")
    except Exception as e:
        out, ok = str(e), False
    open(log, "w", encoding="utf-8").write(out)
    os.makedirs(f"{AP}/done", exist_ok=True)
    shutil.move(pend_path, f"{AP}/done/{aid}.md")
    open(f"{AP}/done/{aid}.result.md", "w", encoding="utf-8").write(f"id: {aid}\nstatus: {'ok' if ok else 'failed'}\nfinished: {datetime.datetime.now().isoformat(timespec='minutes')}\n\n{out[-1500:]}\n")
    notify("DONE" if ok else "WARN", "承認実行", f"{aid} {'完了' if ok else '未完了'}", detail=out[-800:], log=log)
main()
