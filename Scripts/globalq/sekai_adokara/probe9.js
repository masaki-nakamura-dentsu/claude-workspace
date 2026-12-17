const { chromium } = require('/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
const { newTab } = require('/Users/d14461/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/browser_common/newtab');
const fs=require('fs');
(async()=>{
 const b=await chromium.connectOverCDP('http://127.0.0.1:9226');
 const ctx=b.contexts()[0]; const p=await newTab(ctx);
 try{
  await p.goto('https://esq365.sharepoint.com/sites/globalonedentsu/SitePages/info_tool_sanitary.aspx',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(4000);
  const r=await p.evaluate(async()=>{
    const h={Accept:'application/json;odata=nometadata'};
    const fu="/sites/globalonedentsu/SitePages/Global_info_tools.aspx";
    const v=await (await fetch(`/sites/globalonedentsu/_api/web/GetFileByServerRelativeUrl('${fu}')/versions?$select=ID,VersionLabel,Created,Url,CreatedBy/Title&$expand=CreatedBy&$orderby=ID desc&$top=200`,{headers:h})).json();
    const res=[];
    for(const x of (v.value||[])){
      const t=await (await fetch(`/sites/globalonedentsu/_api/web/GetFileByServerRelativeUrl('${fu}')/versions(${x.ID})/$value`)).text();
      const i=t.indexOf('世界のアドから');
      res.push({id:x.ID,label:x.VersionLabel,created:x.Created,len:t.length,has:i>=0,idx:i,kv:t.includes('世界のアドから-KV')||t.includes('%E4%B8%96%E7%95%8C%E3%81%AE%E3%82%A2%E3%83%89%E3%81%8B%E3%82%89-KV')});
    }
    return {n:(v.value||[]).length,res,err:v.error};
  });
  console.log(JSON.stringify(r).slice(0,5000));
 }catch(e){console.log('ERR',e.message)} finally{await p.close();}
 process.exit(0);
})();
