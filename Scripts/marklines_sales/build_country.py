"""MarkLines英語一括(MarkLines_sales_data_en.xlsx)から、SharePoint既存と同形式の「YYYYMM <国>.xlsx」を作る。
使い方: build_country.py <en一括.xlsx> <YYYYMM> <出力フォルダ> [--all-countries]
- 対象=既存と同じ26か国(下記)。--all-countries で一括の全国。その月に数値がある国のみ出力。
- 列=Country..PowerTrain, 1-6月, 上期計, 7-12月, 下期計, Adjusted value('-'), Total。1行目に(units)。
- 行=その年に1つでも数値がある行。書式は template_country.xlsx(既存実ファイル)を踏襲。"""
import sys, os, copy, openpyxl
HERE = os.path.dirname(os.path.abspath(__file__))
C26 = ["Argentina","Australia","Brazil","Canada","China","France","Germany","India","Indonesia","Italy","Japan","Korea","Malaysia","Mexico","New Zealand","Philippines","Poland","Russia","Singapore","South Africa","Spain","Taiwan","Thailand","UK","USA","Vietnam"]
def num(v): return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
def main():
    src, ym, outdir = sys.argv[1], int(sys.argv[2]), sys.argv[3]; allc = "--all-countries" in sys.argv
    yr = ym // 100
    ws = openpyxl.load_workbook(src).worksheets[0]; rows = list(ws.iter_rows(values_only=True)); h = rows[1]
    mcols = {m: h.index(m) for m in range(yr * 100 + 1, yr * 100 + 13) if m in h}
    if ym not in mcols: sys.exit("月が一括に無い: %d" % ym)
    cs = sorted({r[0] for r in rows[2:] if r[0]}) if allc else C26
    os.makedirs(outdir, exist_ok=True); made = []
    for c in cs:
        rs = [r for r in rows[2:] if r[0] == c]
        if not any(num(r[mcols[ym]]) for r in rs): continue
        keep = [r for r in rs if any(num(r[i]) is not None or r[i] in ('TBA','N/A') for i in mcols.values())]
        tw = openpyxl.load_workbook(os.path.join(HERE, "template_country.xlsx")); t = tw.worksheets[0]
        tmpl = [copy.copy(t.cell(3, k)._style) for k in range(1, 26)]
        t.delete_rows(3, t.max_row)
        for n, r in enumerate(keep, start=3):
            vals = list(r[:7]); mv = {}
            for m in range(yr * 100 + 1, yr * 100 + 13):
                v = r[mcols[m]] if m in mcols else '-'
                v = int(v) if isinstance(v, float) and v == int(v) else v
                mv[m] = '-' if v in ('', None) else v
            s = lambda a, b: sum(num(mv[m]) or 0 for m in range(yr * 100 + a, yr * 100 + b + 1))
            def hh(a, b):
                ms = [mv[m] for m in range(yr * 100 + a, yr * 100 + b + 1)]
                if any(num(x) is not None for x in ms): return s(a, b)
                return 'TBA' if 'TBA' in ms else ('N/A' if 'N/A' in ms else '-')
            vals += [mv[m] for m in range(yr * 100 + 1, yr * 100 + 7)] + [hh(1, 6)] + [mv[m] for m in range(yr * 100 + 7, yr * 100 + 13)] + [hh(7, 12), '-', hh(1, 12), '', '']
            for k, v in enumerate(vals, start=1):
                cell = t.cell(n, k, v); cell._style = copy.copy(tmpl[k - 1])
        f = os.path.join(outdir, "%d %s.xlsx" % (ym, c)); tw.save(f); made.append(c)
    print("作成", len(made), "か国:", ",".join(made))
main()
