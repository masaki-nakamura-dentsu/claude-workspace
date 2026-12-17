import json; from urllib.parse import unquote
from playwright.sync_api import sync_playwright
log=json.load(open('drafts.json')); inv={v['id']:int(k) for k,v in log.items()}
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9226',timeout=60000)
    s=b.new_browser_cdp_session(); W={}
    for t in s.send('Target.getTargets')['targetInfos']:
        if t['type']=='page' and '/deeplink/compose/' in t['url']:
            n=inv.get(unquote(t['url'].split('/compose/')[1].split('?')[0]))
            W.setdefault(s.send('Browser.getWindowForTarget',{'targetId':t['targetId']})['windowId'],[]).append(n)
    for w,l in W.items():
        print(w,sorted(l))
        # 2つめのウィンドウも画面内に出す
        g=[t for t in s.send('Target.getTargets')['targetInfos'] if t['type']=='page' and '/deeplink/compose/' in t['url'] and s.send('Browser.getWindowForTarget',{'targetId':t['targetId']})['windowId']==w][0]
        s.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'windowState':'normal'}})
        off=0 if 1 in l else 60
        s.send('Browser.setWindowBounds',{'windowId':w,'bounds':{'left':80+off,'top':60+off,'width':1300,'height':900}})
