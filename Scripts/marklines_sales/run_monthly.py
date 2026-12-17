#!/usr/bin/env python3
"""国別車種別販売台数: MarkLines英語一括をDL→最新月の「YYYYMM <国>.xlsx」(SharePoint既存と同形式・26か国のうちデータのある国)を作る。
出力=06_自動車担当社ポータル/04_国別車種別販売台数/26年N月国別車種別ローデータ/ (同名は上書き=生成物)。国数が前回と変わったときだけTeams通知。
使い方: run_monthly.py [YYYYMM]   SharePoint格納は土門さん運用(自動では入れない)。"""
import os, sys, json, subprocess, datetime, openpyxl
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "notify"))
from teams_notify import notify
BASE = os.path.expanduser("~/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/06_自動車担当社ポータル/04_国別車種別販売台数")
JOB = "国別車種別販売台数"
def main():
    try:
        src = os.path.join(HERE, "state", "MarkLines_sales_data_en.xlsx")
        r = subprocess.run(["node", os.path.join(HERE, "fetch_sales.js"), src, "en"], capture_output=True, text=True, timeout=600)
        if r.returncode: raise RuntimeError("DL失敗: " + (r.stdout + r.stderr)[-300:])
        if len(sys.argv) > 1: ym = int(sys.argv[1])
        else:
            ws = openpyxl.load_workbook(src, read_only=False).worksheets[0]; rows = list(ws.iter_rows(min_row=2, values_only=True)); h = rows[0]
            ym = max(m for m in h[7:] if isinstance(m, (int, float)) and any(isinstance(x[h.index(m)], (int, float)) and x[h.index(m)] for x in rows[1:]))
            ym = int(ym)
        out = os.path.join(BASE, f"{ym % 100}年{ym % 10000 // 100}月国別車種別ローデータ")
        r = subprocess.run([sys.executable, os.path.join(HERE, "build_country.py"), src, str(ym), out], capture_output=True, text=True)
        if r.returncode: raise RuntimeError("生成失敗: " + (r.stdout + r.stderr)[-300:])
        msg = r.stdout.strip(); n = int(msg.split()[1].replace("か国:", "")) if msg.startswith("作成") else 0
        sf = os.path.join(HERE, "state", "last.json"); last = json.load(open(sf)) if os.path.exists(sf) else {}
        json.dump({"ym": ym, "n": n}, open(sf, "w"))
        if last != {"ym": ym, "n": n}: notify("OK", JOB, f"{ym} {n}か国を作成", detail=f"{msg}\n{out}")
        print(msg)
    except BaseException as e:
        notify("ERROR", JOB, "作成に失敗", detail=str(e)[:600]); print("ERROR", e); return 1
if __name__ == "__main__": sys.exit(main())
