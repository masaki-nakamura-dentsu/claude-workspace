import json,sys,time; from urllib.parse import quote,unquote
from playwright.sync_api import sync_playwright
log=json.load(open('drafts.json')); a,b_=int(sys.argv[1]),int(sys.argv[2])
base='https://outlook.cloud.microsoft/mail/deeplink/compose/'
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
    ctx=b.contexts[0]; s=b.new_browser_cdp_session()
    left=[g.url for g in ctx.pages if '/deeplink/compose/' in g.url]
    print('compose tabs before',len(left))
    for n in range(a,b_+1):
        t=s.send('Target.createTarget',{'url':base+quote(log[str(n)]['id'],safe=''),'newWindow':n==a,'background':False})['targetId']
        if n==a: s.send('Browser.setWindowBounds',{'windowId':s.send('Browser.getWindowForTarget',{'targetId':t})['windowId'],'bounds':{'left':80,'top':60,'width':1300,'height':900}})
        time.sleep(2.5)
    def tabs(): return {unquote(g.url.split('/compose/')[1].split('?')[0]):g for g in ctx.pages if '/deeplink/compose/' in g.url}
    T=tabs(); ng=[]
    for n in range(a,b_+1):
        g=T.get(log[str(n)]['id'])
        if not g: ng.append((n,'notab')); continue
        g.bring_to_front()
        try: g.wait_for_function("document.body.innerText.includes('Y6R6nuDAb1') && document.body.innerText.includes('中村')",timeout=30000)
        except Exception: ng.append((n,'noload'))
    inv={v['id']:int(k) for k,v in log.items()}; W={}
    for t in s.send('Target.getTargets')['targetInfos']:
        if t['type']=='page' and '/deeplink/compose/' in t['url']:
            n=inv.get(unquote(t['url'].split('/compose/')[1].split('?')[0]))
            w=s.send('Browser.getWindowForTarget',{'targetId':t['targetId']})['windowId']; W.setdefault(w,[]).append((n,t['targetId']))
    for i,(w,l) in enumerate(sorted(W.items(),key=lambda x:min(n or 999 for n,_ in x[1]))):
        print('window',w,sorted(n or 0 for n,_ in l))
        s.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'windowState':'normal'}})
        s.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'left':80+60*i,'top':60+60*i,'width':1300,'height':900}})
    T=tabs(); T[log[str(a)]['id']].bring_to_front()
    print('ng',ng)
