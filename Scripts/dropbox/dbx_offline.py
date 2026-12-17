#!/usr/bin/env python3
"""Dropbox オンライン専用ファイルをオフライン化(実体化)する。
使い方: dbx_offline.py [--list] [--jobs N] <ファイル|フォルダ>...
 - フォルダは再帰。com.dropbox.placeholder が付いたものだけ対象(実体化済みは触らない)。
 - --list: 対象を数えるだけでDLしない。
 - 実体化は hydrate.swift(NSFileCoordinator)。初回に自動コンパイル(hydrate_bin)。
--online: オンライン専用に戻す。onlineonly_src(監査・修正済み版)のバイナリを使う。
"""
import os, sys, subprocess, argparse
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(os.path.expanduser("~/.cache"), "dbx_hydrate_bin")

def is_placeholder(p):
    try: os.getxattr
    except AttributeError: pass
    r = subprocess.run(["xattr", "-p", "com.dropbox.placeholder", p], capture_output=True)
    return r.returncode == 0

def walk(paths):
    for p in paths:
        if os.path.isdir(p):
            for d, ds, fs in os.walk(p):
                for f in fs: yield os.path.join(d, f)
        elif os.path.exists(p): yield p

def ensure_bin():
    src = os.path.join(HERE, "hydrate.swift")
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(src):
        os.makedirs(os.path.dirname(BIN), exist_ok=True)
        subprocess.run(["swiftc", "-O", src, "-o", BIN], check=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("paths", nargs="+")
    ap.add_argument("--online", action="store_true", help="オンライン専用に戻す(~/.local/bin/onlineonly 使用)")
    ap.add_argument("--list", action="store_true"); ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    if a.online:
        oo = os.path.expanduser("~/.local/bin/onlineonly")
        sys.exit(subprocess.run([oo, "online", "-w", "-t", "600", *a.paths]).returncode)
    with ThreadPoolExecutor(16) as ex:
        files = list(walk(a.paths)); flags = list(ex.map(is_placeholder, files))
    todo = [f for f, x in zip(files, flags) if x]
    print(f"対象 {len(todo)} / 全 {len(files)} ファイル(オンライン専用/全体)")
    if a.list or not todo: return
    ensure_bin()
    def hyd(f):
        r = subprocess.run([BIN, f], capture_output=True, text=True); return f, r.stdout.strip() or r.stderr.strip()
    ok = ng = 0
    with ThreadPoolExecutor(a.jobs) as ex:
        for f, out in ex.map(hyd, todo):
            if out.startswith("-1") or out.startswith("ERR"): ng += 1; print("NG", f, out)
            else: ok += 1
    print(f"完了 成功{ok} 失敗{ng}")
if __name__ == "__main__": main()
