const { chromium } = require('/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
const { newTab } = require('/Users/d14461/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/browser_common/newtab');
const fs=require('fs');
(async()=>{
 const b=await chromium.connectOverCDP('http://127.0.0.1:9226');
 const ctx=b.contexts()[0]; const p=await newTab(ctx);
 try{
  await p.setViewportSize({width:1500,height:950});
  await p.goto('https://teams.cloud.microsoft/v2/',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(15000);
  await p.locator('[data-fui-tree-item-value$="19:d47e2430acc24361a43e55f76c23a057@thread.tacv2"]').first().click(); await p.waitForTimeout(8000);
  const grab=()=>p.evaluate(()=>[...document.querySelectorAll('[data-tid="chat-pane-message"]')].map(m=>{
     const body=m.querySelector('[id^="content-"],[data-tid="message-body-content"],[id^="message-body"]');
     const t=m.querySelector('time'); const mid=(m.closest('[id]')||{}).id||'';
     const c=body?body.cloneNode(true):null;
     if(c){c.querySelectorAll('*').forEach(e=>{[...e.attributes].forEach(a=>{if(!['href','src','colspan','rowspan'].includes(a.name))e.removeAttribute(a.name)})});c.querySelectorAll('a').forEach(a=>{const h=a.getAttribute('href');if(h&&h.includes('safelinks'))try{a.setAttribute('href',new URL(h).searchParams.get('url')||h)}catch(e){}});}
     return {dt:t?(t.getAttribute('datetime')||t.getAttribute('title')||t.innerText):null,mid,html:c?c.innerHTML:null,text:m.innerText.slice(0,60)};
  }));
  let all=new Map();
  for(let i=0;i<25;i++){
    for(const m of await grab()){ if(m.html) all.set(m.html.slice(0,300)+m.html.length,m); }
    const first=[...all.values()].map(m=>m.text).join('|');
    if(first.includes('再開のご案内')||first.includes('マーケティング統括センター・メディア')) break;
    await p.evaluate(()=>{const ms=document.querySelectorAll('[data-tid="chat-pane-message"]'); ms[0]?.scrollIntoView(); document.querySelector('[data-tid="channel-pane-runway"],[data-tid="message-pane-list-viewport"]')?.scrollBy(0,-3000);});
    await p.keyboard.press('PageUp'); await p.waitForTimeout(2500);
  }
  const arr=[...all.values()];
  fs.writeFileSync('teams_posts.json',JSON.stringify(arr,null,1));
  console.log(arr.length); arr.forEach(m=>console.log(m.dt,'|',m.mid,'|',m.text.replace(/\n/g,' '),'|',m.html.length));
 }catch(e){console.log('ERR',e.message)} finally{await p.close();}
 process.exit(0);
})();
