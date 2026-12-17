import json,sys; from urllib.parse import quote,unquote; A,B=int(sys.argv[1]),int(sys.argv[2])
from playwright.sync_api import sync_playwright
log=json.load(open('drafts.json'))
base='https://outlook.cloud.microsoft/mail/deeplink/compose/'
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
    ctx=b.contexts[0]; s=b.new_browser_cdp_session()
    def tabs(): return {unquote(g.url.split('/compose/')[1].split('?')[0]):g for g in ctx.pages if '/deeplink/compose/' in g.url}
    def ok(g):
        try:
            g.bring_to_front(); g.wait_for_function("document.body.innerText.includes('Y6R6nuDAb1') && document.body.innerText.includes('中村')",timeout=45000); return True
        except Exception: return False
    ng=[]
    for n in range(A,B+1):
        i=log[str(n)]['id']; g=tabs().get(i)
        if g and ok(g): continue
        if g:
            try: g.reload(wait_until='domcontentloaded',timeout=90000)
            except Exception as e: print(n,'reload timeout')
        else:
            with ctx.expect_page() as ev: s.send('Target.createTarget',{'url':base+quote(i,safe=''),'newWindow':False,'background':False})
            g=ev.value
        r=ok(g); print(n,'retried',r)
        if not r: ng.append((n,g.url[:50],g.inner_text('body')[-150:]))
    print('ng',ng,'compose tabs',len(tabs()),'missing',[n for n in range(A,B+1) if log[str(n)]['id'] not in tabs()])
    tabs()[log[str(A)]['id']].bring_to_front()
