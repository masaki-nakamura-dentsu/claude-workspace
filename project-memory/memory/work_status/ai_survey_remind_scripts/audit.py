import json,re; from collections import defaultdict; from api import OL
log=json.load(open('drafts.json'))
def page(o,f,key,sel):
    out=[];skip=0
    while True:
        r=o.call('GET',f"{f}?$top=100&$skip={skip}&$filter={key}%20ge%202026-11-26T00:00:00Z&$orderby={key}%20desc&$select={sel}")['value']
        out+=r; skip+=len(r)
        if len(r)<100: return out
def adr(x): return (x.get('EmailAddress') or {}).get('Address','').lower()
with OL() as o:
    sent=page(o,'mailfolders/sentitems/messages','SentDateTime','Subject,ToRecipients,CcRecipients,BccRecipients,SentDateTime,BodyPreview')
    allm=page(o,'messages','ReceivedDateTime','Subject,From,ReceivedDateTime,BodyPreview,IsDraft,ToRecipients')
rem=[m for m in sent if '生成AI活用状況' in (m['Subject'] or '') and 'リマインド' in m['BodyPreview']]
hit=defaultdict(list)
for m in rem:
    for x in m['ToRecipients']: hit[adr(x)].append(m)
miss=[];dup=[];multi=[]
for n in range(1,162):
    v=log.get(str(n))
    if not v: miss.append((n,'nolog')); continue
    h=hit.get(v['to'].lower(),[])
    if not h: miss.append((n,v['name'],v['to']))
    if len(h)>1: dup.append((n,v['name'],[m['SentDateTime'][11:16] for m in h]))
    for m in h:
        if len(m['ToRecipients'])>1 or m['CcRecipients'] or m['BccRecipients']: multi.append((n,v['name'],[adr(x) for k in ('ToRecipients','CcRecipients','BccRecipients') for x in m[k]]))
known={v['to'].lower() for v in log.values()}
print('sent items',len(sent),'reminders',len(rem))
print('matched',161-len(miss)); print('missing',miss); print('dup',dup); print('multi',multi)
print('unknown recipients',[a for a in hit if a not in known])
print('--- bounce/auto')
for m in allm:
    s=m['Subject'] or ''; f=adr(m.get('From') or {})
    if m['IsDraft']: continue
    if re.search(r'(?i)undeliver|delivery.{0,20}fail|配信不能|配信できません|未配信',s) or 'postmaster' in f or 'microsoftexchange' in f: print('NDR',m['ReceivedDateTime'][5:16],f,s[:70],'|',m['BodyPreview'][:200].replace('\n',' '))
    elif re.search(r'(?i)automatic reply|自動応答|自動返信|out of office|不在',s) and '生成AI' in s: print('AUTO',f,'|',m['BodyPreview'][:220].replace('\n',' '))
print('--- replies')
seen=set()
for m in allm:
    f=adr(m.get('From') or {}); s=m['Subject'] or ''
    if not m['IsDraft'] and '生成AI活用状況' in s and f!='masaki.nakamura@dentsu.co.jp' and not re.search(r'(?i)automatic|自動',s) and f not in seen:
        seen.add(f); print(f,'|',m['BodyPreview'].split('From:')[0].split('___')[0].replace('\r','').replace('\n',' ')[:230])
print('reply senders',len(seen))
print('--- drafts')
for m in allm:
    if m['IsDraft'] and '生成AI活用状況' in (m['Subject'] or ''): print([adr(x) for x in m['ToRecipients']],m['BodyPreview'][:60].replace('\n',' '))
