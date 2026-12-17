#!/usr/bin/env python3
"""新車販売速報(最新月)の日英xlsxを作る。使い方: run_flash.py [YYYYMMDD]  → 出力パス2つを標準出力(1行ずつ: ja, en)。
最新月=国別速報14か国のうち10か国以上に当月の記事がある最新の月(今年1〜12月を後ろから探す)。
出力=06_自動車担当社ポータル/03_新車販売速報/ に「2026年11月 販売台数速報_YYYYMMDD.xlsx」「11 New car sales Nov 2026_YYYYMMDD.xlsx」。
同月の過去日付ファイルは同フォルダ内 03_新車販売速報_old/<元の日付>/ へ移す(削除しない)。"""
import os, sys, subprocess, shutil, glob, datetime, re
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import build_flash as bf
OUT = os.path.expanduser("~/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/06_自動車担当社ポータル/03_新車販売速報")
MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def main():
    today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().strftime("%Y%m%d"); y = int(today[:4])
    r = subprocess.run(["node", "fetchall.js", str(y), "state/html"], capture_output=True, text=True, timeout=900)
    if r.returncode or "200" not in r.stdout: sys.exit("取得失敗: " + (r.stdout + r.stderr)[-300:])
    month = None
    for m in range(12, 0, -1):
        n = 0
        for slug, _, _ in bf.SHEETS:
            try: n += bf.items_for(open(f"state/html/ja_{slug}_{y}.html").read(), m, slug) is not None
            except Exception: pass
        if n >= 10: month = m; break
    if not month: sys.exit("速報の最新月を判定できない")
    names = {"ja": f"{y}年{month}月 販売台数速報_{today}.xlsx", "en": f"{month} New car sales {MON[month-1]} {y}_{today}.xlsx"}
    os.makedirs(OUT, exist_ok=True)
    for lang, nm in names.items():
        stem = nm.rsplit("_", 1)[0]
        for old in glob.glob(os.path.join(OUT, stem + "_*.xlsx")):
            od = re.search(r"_(\d{8})\.xlsx$", old)
            if od and od.group(1) != today:
                d = os.path.join(OUT, "03_新車販売速報_old", od.group(1)); os.makedirs(d, exist_ok=True); shutil.move(old, os.path.join(d, os.path.basename(old)))
        bf.build(y, month, lang, "state/html", os.path.join(OUT, nm))
    print(os.path.join(OUT, names["ja"])); print(os.path.join(OUT, names["en"]))
main()
