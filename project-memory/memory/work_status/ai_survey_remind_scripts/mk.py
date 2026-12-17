import sys,re,json,html,openpyxl
from api import OL
F="/Users/d14461/dentsuDropbox Dropbox/中村正樹/Work/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/Project_AI業務活用PJ/アンケート/第2回調査_個別リマインドメール案_20261126_04.xlsx"
URL="https://forms.cloud.microsoft/r/Y6R6nuDAb1"
ORIG=open('orig_id.txt').read().split()[0]
LOG='drafts.json'
try: log=json.load(open(LOG))
except Exception: log={}
rows=list(openpyxl.load_workbook(F,read_only=True)['メール案'].iter_rows(min_row=2,values_only=True))
a,b=int(sys.argv[1]),int(sys.argv[2])
def to_html(t):
    out=[]
    for line in t.replace('\r\n','\n').rstrip().split('\n'):
        e=html.escape(line,quote=False).replace(URL,f'<a href="{URL}">{URL}</a>')
        out.append(f'<div style="font-family:Aptos,Arial,Helvetica,sans-serif;font-size:12pt;color:rgb(0,0,0)">{e or "<br>"}</div>')
    return ''.join(out)+'<div><br></div>'
with OL() as o:
    for r in rows[a-1:b]:
        no,name,to=r[0],r[2],r[3].strip()
        if str(no) in log: print(no,'skip'); continue
        assert re.fullmatch(r'[^@\s;,]+@[^@\s;,]+',to),(no,to)
        assert URL in r[5],no
        d=o.call('POST',f'messages/{ORIG}/createreply',{})
        h=d['Body']['Content']
        m=re.search(r'<body[^>]*>',h); i=m.end() if m else 0
        assert '05:47:34' in h
        h=h[:i]+to_html(r[5])+h[i:].replace('05:47:34','14:47:34')
        o.call('PATCH',f"messages/{d['Id']}",{"ToRecipients":[{"EmailAddress":{"Address":to,"Name":name}}],"CcRecipients":[],"BccRecipients":[],"Body":{"ContentType":"HTML","Content":h}})
        log[str(no)]={'id':d['Id'],'name':name,'to':to}; json.dump(log,open(LOG,'w'),ensure_ascii=False)
        v=o.call('GET',f"messages/{d['Id']}?$select=Subject,ToRecipients,CcRecipients,BccRecipients,IsDraft,Body,ConversationId")
        vh=v['Body']['Content']
        print(no,name,[x['EmailAddress']['Address'] for x in v['ToRecipients']],len(v['CcRecipients']),len(v['BccRecipients']),v['IsDraft'],'link' if f'href="{URL}"' in vh else 'NOLINK',v['Subject'])
        if a==b:
            txt=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<style.*?</style>','',vh.replace('</div>','\n').replace('<br>','\n'),flags=re.S)))
            print(txt[:1800])
            print('BCC in quote:',bool(re.search(r'(?i)\bbcc\b',txt)),'@count',txt.count('@'))
