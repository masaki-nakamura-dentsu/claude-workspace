import openpyxl,re,sys
from collections import Counter
def norm(v):
    if v is None: return None
    if isinstance(v,(int,float)): return ('n',round(float(v),4))
    s=re.sub(r'\s+','',str(v).replace('　',' ')).strip()
    if not s: return None
    m=re.fullmatch(r'(-?\d+(?:\.\d+)?)%',s)
    if m: return ('n',round(float(m.group(1))/100,4))
    m=re.fullmatch(r'-?[\d,]+',s)
    if m: return ('n',float(s.replace(',','')))
    return ('s',s)
def cnt(ws):
    c=Counter()
    for row in ws.iter_rows():
        for x in row:
            n=norm(x.value)
            if n: c[n]+=1
    return c
a=openpyxl.load_workbook(sys.argv[1]); b=openpyxl.load_workbook(sys.argv[2])
print(a.sheetnames==b.sheetnames, a.sheetnames, b.sheetnames) if a.sheetnames!=b.sheetnames else None
for n in b.sheetnames:
    if n not in a.sheetnames: print('MISSING',n); continue
    ca,cb=cnt(a[n]),cnt(b[n])
    only_new=ca-cb; only_ref=cb-ca
    print(f'{n}: new={sum(ca.values())} ref={sum(cb.values())} 新のみ={sum(only_new.values())} 実績のみ={sum(only_ref.values())}')
    for k in list(only_ref)[:6]: print('   実績のみ',k)
    for k in list(only_new)[:4]: print('   新のみ',k)
