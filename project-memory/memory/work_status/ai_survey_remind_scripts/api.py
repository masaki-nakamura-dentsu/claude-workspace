import json,time
from playwright.sync_api import sync_playwright
class OL:
    def __enter__(s):
        s.p=sync_playwright().start()
        s.b=s.p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
        ctx=s.b.contexts[0]; c=s.b.new_browser_cdp_session()
        with ctx.expect_page() as ev:
            t=c.send('Target.createTarget',{'url':'about:blank','newWindow':True,'background':True})['targetId']
        s.pg=ev.value; s.auth=None
        w=c.send('Browser.getWindowForTarget',{'targetId':t})['windowId']
        c.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'left':-2500,'top':-2500,'width':1200,'height':800}})
        def on(req):
            if 'outlook.cloud.microsoft' in req.url and not s.auth:
                a=req.headers.get('authorization','')
                if a.startswith('Bearer '): s.auth=a
        s.pg.on('request',on)
        s.pg.goto('https://outlook.cloud.microsoft/mail/',wait_until='domcontentloaded')
        for _ in range(90):
            if s.auth: break
            s.pg.wait_for_timeout(1000)
        assert s.auth,'no token: '+s.pg.url[:80]
        return s
    def call(s,method,path,body=None):
        r=s.pg.evaluate('''async([m,p,b,a])=>{const r=await fetch('/api/v2.0/me/'+p,{method:m,headers:{authorization:a,'content-type':'application/json'},body:b?JSON.stringify(b):undefined});return [r.status,await r.text()]}''',[method,path,body,s.auth])
        if r[0]>=300: raise RuntimeError(f'{method} {path[:60]} {r[0]} {r[1][:300]}')
        return json.loads(r[1]) if r[1] else {}
    def __exit__(s,*a):
        s.pg.close(); s.p.stop()
