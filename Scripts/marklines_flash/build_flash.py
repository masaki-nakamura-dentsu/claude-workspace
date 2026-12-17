import re, sys, openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L
sys.path.insert(0,'.')
from flashparse import parse

SHEETS=[('usa','米国','USA'),('canada','カナダ','Canada'),('mexico','メキシコ','Mexico'),('germany','ドイツ','Germany'),('uk','英国','UK'),
('france','フランス','France'),('italy','イタリア','Italy'),('spain','スペイン','Spain'),('japan','日本','Japan'),('china','中国','China'),
('korea','韓国','Korea'),('india','インド','India'),('indonesia','インドネシア','Indonesia'),('australia','オーストラリア','Australia')]
SUMMARY=[('Americas',[('USA','usa'),('Canada','canada'),('Mexico','mexico'),('Brazil',None)]),
('EMEA',[('Germany','germany'),('UK','uk'),('France ','france'),('Italy ','italy'),('Spain','spain')]),
('APAC',[('Japan','japan'),('China',None),('Taiwan',None),('Korea','korea'),('India',None),('Thailand',None),('Indonesia',None),('Vietnam',None),('Malaysia ',None),('Philippines',None),('Australia','australia')])]
F=lambda **k: Font(name='Arial',size=8,**k)
thin=Side(style='medium',color='FF000000')
BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
HDR=PatternFill('solid',fgColor='FFD6E6FF')

def conv(t):
    s=t.strip()
    if re.fullmatch(r'-?[\d,]+',s) and re.search(r'\d',s) and not re.fullmatch(r'-?\d{1,2}',s) or re.fullmatch(r'-?\d{1,3}(,\d{3})+',s):
        return int(s.replace(',','')),'#,##0'
    if re.fullmatch(r'-?\d+(\.\d+)?%',s): return round(float(s[:-1])/100,6),'0.0%'
    if re.fullmatch(r'-?\d+\.\d+',s): return float(s),'General'
    if re.fullmatch(r'\d{1,2}',s): return int(s),'General'
    return t,'General'

def items_for(page,month,slug=''):
    it=parse(page,month)
    if it is None: return None
    out=[];seen=False
    for k,v in it:
        if k=='text' and not seen: continue   # 先頭の「○月 販売台数速報」「日付」「＊注意書き」は落とす
        seen=True
        if k=='title' and out and out[-1][0]=='title' and not out[-1][2]: out[-1]=('title',out[-1][1]+' '+v,False)
        else: out.append((k,v,False) if k!='table' else (k,v,None))
    res=[(k,v) for k,v,_ in out]
    m=[]   # 表題直後の短い補足「(Wholesales)」は表題に合流させる
    for k,v in res:
        if k=='text' and m and m[-1][0]=='title' and re.fullmatch(r'[\(（][^・]{1,30}[\)）]',v): m[-1]=('title',m[-1][1]+' '+v)
        else: m.append((k,v))
    res=m
    res=[(k,v) for k,v in res if not (k=='text' and (re.match(r'^[\(（].*(こちら|Breakdown by vehicle type).*[\)）]',v) or re.fullmatch(r'[④-⑩]\+[⑤-⑩](\+[⑤-⑩])?',v) or re.fullmatch(r'[④-⑩](\+[⑤-⑩])+',v)))]
    if slug=='japan':   # 実績ファイルは ①〜③(全体・登録車・軽)まで。車種別内訳・輸入車は載せない
        t=0;cut=len(res)
        for i,(k,v) in enumerate(res):
            if k=='title':
                t+=1
                if t==5: cut=i;break
        res=res[:cut]
    return res

def write_sheet(ws,items):
    r=1;prev=None
    for k,v in items:
        if k=='title' and prev is not None and prev!='title': r+=1
        if k=='title':
            c=ws.cell(r,1,v); c.font=F(bold=True); r+=1
        elif k=='text':
            c=ws.cell(r,1,v); c.font=F(); r+=1
        else:
            r=write_table(ws,v,r)
        prev=k
    ws.sheet_view.showGridLines=True

def write_table(ws,rows,r0):
    occ={}; maxc=0
    nh=0
    for i,row in enumerate(rows):
        if all(c['th'] for c in row) : nh=i+1
    for i,row in enumerate(rows):
        r=r0+i; col=1
        for c in row:
            while (r,col) in occ: col+=1
            v,fmt=(c['t'],'General') if (c['th'] or i<nh) else conv(c['t'])
            if i<nh or c['th']: v,fmt=c['t'],'General'
            while type(ws.cell(r,col)).__name__=='MergedCell': col+=1
            cell=ws.cell(r,col,v); cell.number_format=fmt
            hdr=i<nh
            cell.font=F(bold=hdr); cell.border=BOX
            if hdr: cell.fill=HDR; cell.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
            elif isinstance(v,(int,float)): cell.alignment=Alignment(horizontal='right')
            else: cell.alignment=Alignment(horizontal='left')
            for dr in range(c['rs']):
                for dc in range(c['cs']):
                    occ[(r+dr,col+dc)]=1
                    if dr or dc:
                        x=ws.cell(r+dr,col+dc); x.border=BOX
                        if hdr: x.fill=HDR
            if c['rs']>1 or c['cs']>1:
                ws.merge_cells(start_row=r,start_column=col,end_row=r+c['rs']-1,end_column=col+c['cs']-1)
            col+=c['cs']; maxc=max(maxc,col-1)
    return max([r0+len(rows)]+[k[0]+1 for k in occ])

def build(year,month,lang,htmldir,out):
    wb=openpyxl.Workbook(); ws0=wb.active
    heads={}; data={}
    for slug,ja,en in SHEETS:
        pg=open(f'{htmldir}/{lang}_{slug}_{year}.html').read()
        it=items_for(pg,month,slug); data[slug]=it
        if it is None: continue
        ws=wb.create_sheet(ja if lang=='ja' else en); write_sheet(ws,it)
        # 見出し(サマリー用): 国名で始まる最初のtitle(記事の見出し)。表タイトルしか無い国は空
        if len(it)>1 and it[0][0]=='title' and it[1][0]=='text': heads[slug]=it[0][1]
    # サマリー
    ws0.title='サマリー' if lang=='ja' else 'Outline'; wb.move_sheet(ws0,-len(wb.sheetnames)+1)
    ws0['A1']=(f'■ 主要国販売台数速報  {str(year)[2:]}年{month}月' if lang=='ja' else f'■ Key market sales update {["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][month-1]} {year}')
    r=2
    for grp,cs in SUMMARY:
        ws0.cell(r,1,grp); 
        for name,slug in cs:
            ws0.cell(r,2,name)
            h=heads.get(slug) if slug else None
            # 記事見出しが無い国(表タイトルのみ)は空欄=実績ファイルと同じ
            if h: ws0.cell(r,3,h)
            for c in (1,2,3): ws0.cell(r,c).border=Border(*(Side(style='thin'),)*4)
            r+=1
        ws0.merge_cells(start_row=r-len(cs),start_column=1,end_row=r-1,end_column=1)
        ws0.cell(r-len(cs),1).alignment=Alignment(vertical='center')
    ws0.column_dimensions['C'].width=150
    wb.save(out); return data

if __name__=='__main__':
    y,m,lang,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
    build(y,m,lang,'ml_html',out); print(out)
