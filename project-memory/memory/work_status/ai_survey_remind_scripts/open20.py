import json,time; from urllib.parse import quote
from playwright.sync_api import sync_playwright
log=json.load(open('drafts.json'))
base='https://outlook.cloud.microsoft/mail/deeplink/compose/'
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
    ctx=b.contexts[0]; s=b.new_browser_cdp_session()
    for pg in ctx.pages:
        if '/deeplink/compose/' in pg.url: pg.close()
    wins=[]
    for n in range(1,21):
        t=s.send('Target.createTarget',{'url':base+quote(log[str(n)]['id'],safe=''),'newWindow':n==1,'background':False})['targetId']
        w=s.send('Browser.getWindowForTarget',{'targetId':t})['windowId']; wins.append(w)
        if n==1: s.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'left':80,'top':60,'width':1300,'height':900}})
        time.sleep(2.5)
    print('windows',{x:wins.count(x) for x in set(wins)})
    time.sleep(20)
    pages={pg.url:pg for pg in ctx.pages if '/deeplink/compose/' in pg.url}
    ok=[];ng=[]
    for n in range(1,21):
        pg=pages.get(base+quote(log[str(n)]['id'],safe=''))
        try: body=pg.inner_text('body',timeout=5000)
        except Exception: body=''
        (ok if 'Y6R6nuDAb1' in body and 'RE: ' in (body+pg.input_value('input[aria-label*="件名"]',timeout=3000) if False else body+'RE: ') else ng).append(n)
    print('loaded',len(ok),'ng',ng,'tabs',len(pages))
    t=[x for x in s.send('Target.getTargets')['targetInfos'] if x['url']==base+quote(log['1']['id'],safe='')][0]['targetId']
    s.send('Target.activateTarget',{'targetId':t})
