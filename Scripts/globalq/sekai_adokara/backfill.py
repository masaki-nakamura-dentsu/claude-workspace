import json,time,sys
from fapi import call
from clean_expr import clean
fid=open('tmp_flow_id.txt').read().strip()
posts=json.load(open('teams_posts.json'))
posts.sort(key=lambda m:int(m['mid'].split('-')[-1]))
skip={'message-body-1796803588282'}   # 12/9 8:06 の初回版(8:09 に再投稿あり)
log=open('backfill.log','a')
def L(*a):
    s=' '.join(str(x) for x in a); print(s); log.write(s+'\n'); log.flush()
done=set(l.split()[0] for l in open('backfill.done')) if __import__('os').path.exists('backfill.done') else set()
for m in posts:
    if m['mid'] in skip or m['mid'] in done: continue
    c,j=call('GET',f'/flows/{fid}'); p=j['properties']; d=p['definition']
    sample=m['html'].replace('@','@@').replace("'","''")
    sample=m['html'].replace('@','@@')
    d['actions']['Raw']={"runAfter":{},"type":"Compose","inputs":sample}
    d['actions']['CleanHtml']['inputs']="@"+clean("outputs('Raw')")
    d['actions']['CleanHtml']['runAfter']={"Raw":["Succeeded"]}
    d['actions']['Condition']['expression']={"equals":["a","a"]}
    c,j=call('PATCH',f'/flows/{fid}',{"properties":{"displayName":p['displayName'],"definition":d,"connectionReferences":p['connectionReferences'],"state":"Started"}})
    if c>=300: L('PATCH FAIL',m['mid'],c,str(j)[:200]); sys.exit(1)
    c,j=call('POST',f'/flows/{fid}/triggers/manual/run',{})
    time.sleep(6)
    for i in range(40):
        c,j=call('GET',f'/flows/{fid}/runs?$top=1'); r=j['value'][0]; st=r['properties']['status']
        if st not in('Running','Waiting'): break
        time.sleep(4)
    L(m['mid'],st,r['name'][-8:],m['html'][:60].replace('\n',' '))
    if st!='Succeeded': L('STOP'); sys.exit(1)
    open('backfill.done','a').write(m['mid']+'\n')
    time.sleep(2)
L('ALL DONE')
