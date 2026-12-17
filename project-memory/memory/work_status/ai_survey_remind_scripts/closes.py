import json,sys,urllib.request; from urllib.parse import unquote; A,B=int(sys.argv[1]),int(sys.argv[2])
log=json.load(open('drafts.json')); inv={v['id']:int(k) for k,v in log.items()}
def get(u): return urllib.request.urlopen('http://127.0.0.1:9226'+u,timeout=30).read()
closed=[];keep=[]
for t in json.loads(get('/json/list')):
    if t['type']!='page' or '/deeplink/compose/' not in t['url']: continue
    n=inv.get(unquote(t['url'].split('/compose/')[1].split('?')[0]))
    if n and A<=n<=B: get('/json/close/'+t['id']); closed.append(n)
    else: keep.append(n)
print('closed',sorted(closed)); print('keep',sorted(keep,key=lambda x:x or 0))
