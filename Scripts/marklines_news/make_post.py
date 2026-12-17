#!/usr/bin/env python3
"""単体実行: make_post.py YYYYMMDD  -- state/sel_<日付>.json の選別結果から、投稿用 state/post_<日付>.html/.txt を作る。"""
import sys, os, json, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
sp = importlib.util.spec_from_file_location("rd", os.path.join(H, "run_daily.py")); rd = importlib.util.module_from_spec(sp); sp.loader.exec_module(rd)
import post_builder as pb
def make(today, items):
    st = os.path.join(H, "state"); res = pb.summarize(items, rd.llm, os.path.join(st, f"post_{today}.json"))
    (jh, jt), (eh, et) = pb.build(items, res, rd.SECS)
    sep_h = "<p>――――――――――――――――――――――――――――――――――――――――</p><p>&nbsp;</p>"; sep_t = "―" * 40 + "\n"
    h = jh + sep_h + eh; t = jt + "\n" + sep_t + "\n" + et   # 前任者と同じ1通: 日本語→区切り線→英語
    open(os.path.join(st, f"post_{today}.html"), "w").write(h); open(os.path.join(st, f"post_{today}.txt"), "w").write(t)
    return jh, eh
if __name__ == "__main__":
    today = sys.argv[1]; sel = json.load(open(os.path.join(H, "state", f"sel_{today}.json")))
    byid = {c["id"]: c for c in rd.load_candidates(today, set())}
    items = [{"id": s["id"], "sec": rd.KEY[s["sec"]], "title": byid[s["id"]]["title"], "ja": rd.clean_ja(byid[s["id"]]["body"])} for s in sel]
    jh, eh = make(today, items); print(len(jh.encode()), len(eh.encode()), "bytes html (ja, en)")
