#!/usr/bin/env python3
"""KGIKPI更新履歴フォルダ(アレココSP)の閲覧者を、Power BIセマンティックモデルのRead以上に揃える。
正=PBI(9226: 中村のブラウザ) / 反映先=SP(同じ9226。中村にフルコントロール付与済み, 2026-11-11)。--apply なしは差分表示のみ。
不変: GBC 所有者・中村(投稿)・aicon(フルコントロール)。PBI取得失敗・件数異常時は何もしない。
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "browser_common")); from newtab import new_tab, new_tab_async
import sys, json, time, datetime as dt, os
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "notify"))
from teams_notify import notify

SITE = "https://esq365.sharepoint.com/sites/GBCarekoko"
FOLDER = "/sites/GBCarekoko/DocLib1/KPI／KGIレポート_定期保存"
G = "4656808f-2e02-44ce-9333-83518ae6624a"; D = "bae9c380-3cb2-4860-b2a8-96d1f1486aec"
KEEP = {"i:0#.f|membership|masaki.nakamura@dentsu.co.jp", "i:0#.f|membership|aicon@dentsu.co.jp"}
KEEP_TITLES = {"GBC 所有者"}
MAX_REMOVE = 3
LOG = Path.home() / "Library/Logs/kgikpi_folder_sync.log"
APPLY = "--apply" in sys.argv
JOB = "KGIKPI権限同期"

class LoginNeeded(Exception): pass

def log(m):
    s = f"{dt.datetime.now():%F %T} {m}"; print(s)
    LOG.parent.mkdir(exist_ok=True); LOG.open("a").write(s + "\n")

PBJS = """async ([t,g,d])=>{const x=await fetch(`https://api.powerbi.com/v1.0/myorg/groups/${g}/datasets/${d}/users`,{headers:{Authorization:'Bearer '+t}});return [x.status,await x.json()];}"""
SPJS = """async ([site,folder,desired,apply,keep,keepTitles,maxRemove])=>{
const J={Accept:'application/json;odata=nometadata','Content-Type':'application/json;odata=nometadata'};
const fp=`decodedurl='${encodeURIComponent(folder)}'`;
const dg=async()=>(await (await fetch(site+'/_api/contextinfo',{method:'POST',headers:J})).json()).FormDigestValue;
const item=site+`/_api/web/GetFolderByServerRelativePath(${fp})/ListItemAllFields`;
let r=await fetch(item+'/RoleAssignments?$expand=Member,RoleDefinitionBindings',{headers:J});
if(r.status!=200) return {error:'RA '+r.status};
const ra=(await r.json()).value.map(a=>({id:a.Member.Id,title:a.Member.Title,login:a.Member.LoginName,roles:a.RoleDefinitionBindings.map(b=>b.Name)}));
const rd=(await (await fetch(site+'/_api/web/roledefinitions?$select=Id,Name',{headers:J})).json()).value.find(x=>x.Name==='閲覧');
const cur=new Set(ra.map(a=>a.login.toLowerCase())); const want=new Set(desired.map(x=>x.toLowerCase()));
const add=desired.filter(l=>!cur.has(l.toLowerCase()));
const rem=ra.filter(a=>!keep.includes(a.login.toLowerCase())&&!keepTitles.includes(a.title)&&!want.has(a.login.toLowerCase()));
const out={add,remove:rem.map(a=>a.title),done:[],fail:[]};
if(!apply) return out;
if(rem.length>maxRemove) {out.error='remove too many';return out;}
const base=site+`/_api/web/GetFolderByServerRelativePath(${fp})/ListItemAllFields`;
for(const l of add){ try{
  let e=await fetch(site+'/_api/web/ensureuser',{method:'POST',headers:{...J,'X-RequestDigest':await dg()},body:JSON.stringify({logonName:l})});
  if(e.status!=200){out.fail.push([l,'ensureuser '+e.status]);continue;}
  const pid=(await e.json()).Id;
  const a=await fetch(base+`/roleassignments/addroleassignment(principalid=${pid},roledefid=${rd.Id})`,{method:'POST',headers:{...J,'X-RequestDigest':await dg()}});
  (a.status==200?out.done:out.fail).push([l,'add '+a.status]);}catch(x){out.fail.push([l,String(x)])}}
for(const a of rem){ const d=await fetch(base+`/roleassignments/getbyprincipalid(${a.id})`,{method:'DELETE',headers:{...J,'X-RequestDigest':await dg(),'X-HTTP-Method':'DELETE'}});
  (d.status==200?out.done:out.fail).push([a.title,'remove '+d.status]);}
return out;}"""

def ensure_aicon_browser():
    import socket, subprocess
    def up():
        with socket.socket() as k:
            k.settimeout(1); return k.connect_ex(("127.0.0.1", 9228)) == 0
    if up(): return
    subprocess.Popen(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new",
        f"--user-data-dir={Path.home()}/.chrome-profiles/aicon-bot", "--remote-debugging-port=9228", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(20):
        time.sleep(1)
        if up(): return
    raise RuntimeError("aiconブラウザ起動不可")

def main():
    with sync_playwright() as p:
        # 1) PBI
        pb = new_tab(p.chromium.connect_over_cdp("http://localhost:9226").contexts[0])
        try:
            pb.goto("https://app.powerbi.com/home", wait_until="domcontentloaded", timeout=90000)
            res = None
            for _ in range(30):
                # home は読込後にも自動遷移するため、遷移で評価が中断されたら待って取り直す(PBJSは読み取りのみ)
                try:
                    t = pb.evaluate("()=>window.powerBIAccessToken||null")
                    if t:
                        res = pb.evaluate(PBJS, [t, G, D])
                        break
                except Exception as e:
                    if "Execution context was destroyed" not in str(e): raise
                time.sleep(2)
            if not res: raise RuntimeError("PBIトークン取得不可")
            s, j = res
        finally: pb.close()
        if s != 200 or len(j.get("value", [])) < 5: raise RuntimeError(f"PBI取得異常 status={s} n={len(j.get('value',[]))}")
        desired = []
        for u in j["value"]:
            i = u["identifier"]
            desired.append(f"c:0t.c|tenant|{i}" if u["principalType"] == "Group" else f"i:0#.f|membership|{i}")
        # 2) SP
        sp = new_tab(p.chromium.connect_over_cdp("http://localhost:9226").contexts[0])
        try:
            sp.goto(SITE + "/_api/web/title", wait_until="domcontentloaded", timeout=90000)
            if "/_api/web/title" not in sp.url: raise LoginNeeded("SP未ログイン(9226): " + sp.url[:80])
            # セッション切れはリダイレクトではなく 401/403 で返ることがある(2026-11-11)。currentuserで確認
            st = sp.evaluate("""async (s)=>(await fetch(s+'/_api/web/currentuser?$select=Title',{headers:{Accept:'application/json;odata=nometadata'}})).status""", SITE)
            if st != 200: raise LoginNeeded(f"SPセッション無効(currentuser {st})")
            out = sp.evaluate(SPJS, [SITE, FOLDER, desired, APPLY, [k.lower() for k in KEEP], list(KEEP_TITLES), MAX_REMOVE])
        finally: sp.close()
    log(("APPLY " if APPLY else "DRY ") + json.dumps(out, ensure_ascii=False))
    if out.get("error"): raise RuntimeError(out["error"])
    if APPLY and (out["add"] or out["remove"]):
        lvl = "ERROR" if out["fail"] else "INFO"
        notify(lvl, JOB, f"追加{len(out['add'])}/削除{len(out['remove'])}" + (f"/失敗{len(out['fail'])}" if out["fail"] else ""),
               detail=json.dumps(out, ensure_ascii=False), log=str(LOG))
    return out

if __name__ == "__main__":
    try: main()
    except LoginNeeded as e:
        log("LOGIN " + repr(e))
        if APPLY: notify("WAIT", JOB, "SPログイン切れ(中村/9226)", detail="9226のブラウザ(中村)でSharePointに再ログインしてください。" + repr(e), log=str(LOG))
        sys.exit(1)
    except Exception as e:
        log("FAIL " + repr(e))
        if APPLY: notify("ERROR", JOB, "同期失敗(変更なし)", detail=repr(e), log=str(LOG))
        sys.exit(1)
