import re, html
from html.parser import HTMLParser
MON=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']

def section_html(page, month):
    a=f'<a id="{MON[month-1]}"></a>'
    i=page.find(a)
    if i<0: return None
    j=page.find('<h3>',i+10)
    # section ends at next month's h3 or end of the section div
    if j>0: return page[i:j]
    k=page.find('</div>\n</div>',i)
    return page[i:k] if k>0 else page[i:i+400000]

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.items=[]; s.buf=''; s.tbl=None; s.row=None; s.cell=None; s.bold=0; s.pcls=None; s.inp=False; s.boldbuf=None
    def flush(s):
        if s.buf.strip() or s.buf.strip('\n'):
            pass
    def handle_starttag(s,t,a):
        a=dict(a)
        if s.tbl is not None:
            if t=='tr': s.row=[]
            elif t in('td','th'):
                s.cell={'t':'','rs':int(a.get('rowspan',1) or 1),'cs':int(a.get('colspan',1) or 1),'th':t=='th'}
            elif t=='br' and s.cell is not None: s.cell['t']+=' '
            return
        if t=='table': s.emit_text(); s.tbl=[]
        elif t=='br': s.buf+='\n'
        elif t=='p': s.emit_text(); s.pcls=a.get('class')
        elif t=='strong' or t=='b': s.emit_text(); s.bold+=1
        elif t=='h3': s.emit_text()
    def handle_endtag(s,t):
        if s.tbl is not None:
            if t in('td','th') and s.cell is not None: s.cell['t']=re.sub(r'\s+',' ',s.cell['t']).strip(); s.row.append(s.cell); s.cell=None
            elif t=='tr' and s.row is not None: s.tbl.append(s.row); s.row=None
            elif t=='table': s.items.append(('table',s.tbl)); s.tbl=None
            return
        if t in('strong','b'): s.emit_text(bold=True); s.bold=max(0,s.bold-1)
        elif t in ('p','h3'): s.emit_text()
    def handle_data(s,d):
        if s.tbl is not None:
            if s.cell is not None: s.cell['t']+=d
            return
        s.buf+=d
    def emit_text(s,bold=False):
        t=s.buf; s.buf=''
        if not t.strip(): return
        for ln in t.split('\n'):
            ln=ln.replace('\xa0',' ').strip()
            if ln: s.items.append(('title' if (bold or s.bold) else 'text',ln))

def parse(page, month):
    sec=section_html(page,month)
    if sec is None: return None
    p=P(); p.feed(sec); p.emit_text()
    return p.items
