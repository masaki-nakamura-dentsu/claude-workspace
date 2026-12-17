import json; from urllib.parse import quote,unquote
from playwright.sync_api import sync_playwright
log=json.load(open('drafts.json'))
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
    ctx=b.contexts[0]
    def tabs(): return {unquote(g.url.split('/compose/')[1].split('?')[0]):g for g in ctx.pages if '/deeplink/compose/' in g.url}
    T=tabs(); ng=[]
    for n in range(1,21):
        i=log[str(n)]['id']; g=T.get(i)
        if not g:
            g=ctx.new_page(); g.goto('https://outlook.cloud.microsoft/mail/deeplink/compose/'+quote(i,safe=''),wait_until='domcontentloaded'); print('reopened',n)
        g.bring_to_front()
        try: g.wait_for_function("document.body.innerText.includes('Y6R6nuDAb1') && document.body.innerText.includes('中村正樹')",timeout=30000)
        except Exception: ng.append((n,g.url[:60],g.inner_text('body')[-200:]))
    print('ng',ng,'tabs',len(tabs()))
    g=tabs()[log['1']['id']]; g.bring_to_front()
    s=ctx.new_cdp_session(g)
    w=s.send('Browser.getWindowForTarget')
    s.send('Browser.setWindowBounds',{'windowId':w['windowId'],'bounds':{'windowState':'normal'}})
    s.send('Browser.setWindowBounds',{'windowId':w['windowId'],'bounds':{'left':80,'top':60,'width':1300,'height':900}})
    print(w)
    g.screenshot(path='two.png')
