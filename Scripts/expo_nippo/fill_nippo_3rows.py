#!/usr/bin/env python3 -I
"""ベオグラード万博 業務日誌(様式7)の月シートへ、日付ごとの稼働を書き込む。
XMLを直接編集(ロゴ画像・入力規則・書式を壊さないため openpyxl は使わない)。
使い方: fill_nippo.py IN.xlsx OUT.xlsx entries.json
entries.json: {"202612": {"2026-12-02": [["10:00","11:00","", "業務内容"], ...]}}
  各日2行まで(様式の1日=2行)。休憩は "" か "1:00"。"""
import sys, re, json, zipfile, datetime as dt
from xml.sax.saxutils import escape

src, dst, ej = sys.argv[1:4]
entries = json.load(open(ej, encoding='utf8'))
zin = zipfile.ZipFile(src)
wb = zin.read('xl/workbook.xml').decode('utf8')
rels = zin.read('xl/_rels/workbook.xml.rels').decode('utf8')
def sheet_path(name):
    rid = re.search(r'<sheet name="%s"[^>]*r:id="(rId\d+)"' % name, wb).group(1)
    tgt = re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid, rels) or re.search(r'Target="([^"]+)"[^>]*Id="%s"' % rid, rels)
    return 'xl/' + tgt.group(1)
def frac(hhmm):
    h, m = hhmm.split(':'); return (int(h) * 60 + int(m)) / 1440
def serial(d): return (d - dt.date(1899, 12, 30)).days
out = {}
for sheet, days in entries.items():
    p = sheet_path(sheet); s = zin.read(p).decode('utf8')
    for ds, rows in days.items():
        d = dt.date.fromisoformat(ds)
        m = re.search(r'<row r="(\d+)"[^>]*><c r="A\1"[^>]*><v>%d</v>' % serial(d), s)
        assert m, f'{sheet} {ds} の行が見つからない'
        r0 = int(m.group(1))
        assert len(rows) <= 3
        for i, (st, en, br, text) in enumerate(rows):
            r = r0 + i
            def setc(col, xml_inner, t=None):
                global s
                pat = re.compile(r'<c r="%s%d"( s="\d+")?(?: t="\w+")?(?:/>|>.*?</c>)' % (col, r), re.S)
                mm = pat.search(s); assert mm, f'{col}{r}'
                style = mm.group(1) or ''
                new = f'<c r="{col}{r}"{style}' + (f' t="{t}"' if t else '') + ('>' + xml_inner + '</c>' if xml_inner else '/>')
                s = s[:mm.start()] + new + s[mm.end():]
            setc('C', f'<v>{frac(st)!r}</v>'); setc('D', f'<v>{frac(en)!r}</v>')
            setc('E', f'<v>{frac(br)!r}</v>' if br else '')
            # F は既存の数式(D-C-E)のまま、キャッシュ値だけ更新
            fm = re.search(r'(<c r="F%d"[^>]*>)(<f[^>]*/>|<f[^>]*>.*?</f>)<v>[^<]*</v>' % r, s)
            val = frac(en) - frac(st) - (frac(br) if br else 0)
            s = s[:fm.start()] + fm.group(1) + fm.group(2) + f'<v>{val!r}</v>' + s[fm.end():]
            setc('G', f'<is><t>{escape(text)}</t></is>', t='inlineStr')
    out[p] = s
# 合計セルのキャッシュは再計算させる
wb2 = re.sub(r'<calcPr([^>]*)/>', lambda m: '<calcPr%s fullCalcOnLoad="1"/>' % m.group(1) if 'fullCalcOnLoad' not in m.group(1) else m.group(0), wb)
zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename in out: data = out[it.filename].encode('utf8')
    elif it.filename == 'xl/workbook.xml': data = wb2.encode('utf8')
    zout.writestr(it, data)
zout.close(); print('wrote', dst)
