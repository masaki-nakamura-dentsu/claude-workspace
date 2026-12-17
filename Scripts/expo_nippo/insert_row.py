import zipfile,re,sys
src,dst,at=sys.argv[1],sys.argv[2],int(sys.argv[3])   # at: 新しい行の番号(以降を+1)
z=zipfile.ZipFile(src); names=z.namelist()
wbx=z.read('xl/workbook.xml').decode(); rels=z.read('xl/_rels/workbook.xml.rels').decode()
rid=re.search(r'<sheet name="202612"[^>]*r:id="(rId\d+)"',wbx).group(1)
p='xl/'+re.search(r'Id="%s"[^>]*Target="([^"]+)"'%rid,rels).group(1) if re.search(r'Id="%s"[^>]*Target="([^"]+)"'%rid,rels) else 'xl/'+re.search(r'Target="([^"]+)"[^>]*Id="%s"'%rid,rels).group(1)
s=z.read(p).decode()
def shift_row(m):
    n=int(m.group(1))
    if n<at: return m.group(0)
    t=m.group(0)
    t=re.sub(r'<row r="%d"'%n,'<row r="%d"'%(n+1),t,1)
    t=re.sub(r'(<c r="[A-Z]+)%d"'%n,lambda k:k.group(1)+'%d"'%(n+1),t)
    return t
s=re.sub(r'<row r="(\d+)".*?</row>',shift_row,s,flags=re.S)
# 新しい行: 直前の行(at-1)の書式コピー、値なし
prev=re.search(r'<row r="%d".*?</row>'%(at-1),s,re.S).group(0)
new=prev.replace('r="%d"'%(at-1),'r="%d"'%at)
new=re.sub(r'(<c r="[A-Z]+)%d"'%(at-1),lambda k:k.group(1)+'%d"'%at,new)
new=re.sub(r'<c r="([ABCDEGHIJ]%d)"( s="\d+")?(?: t="\w+")?(?:/>|>.*?</c>)'%at,lambda k:'<c r="%s"%s/>'%(k.group(1),k.group(2) or ''),new,flags=re.S)
new=re.sub(r'(<c r="F%d"[^>]*>)(<f[^>]*/>|<f[^>]*>.*?</f>)<v>[^<]*</v>'%at,r'\1\2<v>0</v>',new)
s=s.replace('<row r="%d"'%(at+1),new+'<row r="%d"'%(at+1),1)
# merges
def mg(m):
    a,b,c,d=m.groups()
    return '<mergeCell ref="%s%d:%s%d"/>'%(a,int(b)+(1 if int(b)>=at else 0),c,int(d)+(1 if int(d)>=at else 0))
s=re.sub(r'<mergeCell ref="([A-Z]+)(\d+):([A-Z]+)(\d+)"/>',mg,s)
# 当日ブロック(at-2〜at-1)の A/B 結合を3行に
s=s.replace('ref="A%d:A%d"'%(at-2,at-1) if False else 'ref="A%d:A%d"'%(at-2,at),'ref="A%d:A%d"'%(at-2,at+1))
s=s.replace('ref="B%d:B%d"'%(at-2,at),'ref="B%d:B%d"'%(at-2,at+1))
n=int(re.search(r'<mergeCells count="(\d+)"',s).group(1))
s=s.replace('<mergeCells count="%d">'%n,'<mergeCells count="%d"><mergeCell ref="G%d:H%d"/>'%(n+1,at,at),1)
# 参照
s=re.sub(r'SUM\(F10:F(\d+)\)',lambda m:'SUM(F10:F%d)'%(int(m.group(1))+1),s)
s=re.sub(r'(<f t="shared" ref="F\d+:F)(\d+)"',lambda m:m.group(1)+str(int(m.group(2))+1)+'"',s)
s=re.sub(r'sqref="([CD]10):([CD])(\d+)"',lambda m:'sqref="%s:%s%d"'%(m.group(1),m.group(2),int(m.group(3))+1),s)
s=re.sub(r'<dimension ref="A1:J(\d+)"',lambda m:'<dimension ref="A1:J%d"'%(int(m.group(1))+1),s)
zo=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for it in z.infolist():
    if it.filename=='xl/calcChain.xml': continue
    d=z.read(it.filename)
    if it.filename==p: d=s.encode()
    if it.filename=='[Content_Types].xml': d=re.sub(rb'<Override[^>]*calcChain[^>]*/>',b'',d)
    if it.filename=='xl/_rels/workbook.xml.rels': d=re.sub(rb'<Relationship [^>]*calcChain[^>]*/>',b'',d)
    zo.writestr(it,d)
zo.close(); print('ok')
