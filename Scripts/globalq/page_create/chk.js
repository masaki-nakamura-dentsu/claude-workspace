const { chromium } = require('/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
(async()=>{
 const b=await chromium.connectOverCDP('http://127.0.0.1:9226');
 const page=b.contexts()[0].pages().find(p=>p.url().includes('/SitePages/4koma_016.aspx'));
 const meta=await page.evaluate(async()=>{const S='https://esq365.sharepoint.com/sites/globalonedentsu';const r=await fetch(S+"/_api/web/lists/GetByTitle('サイトのページ')/items(774)?$select=FileLeafRef,Title,PageLayoutType,OData__UIVersionString",{headers:{Accept:'application/json;odata=nometadata'},credentials:'include'});return r.json();});
 console.log(JSON.stringify(meta));
 await page.goto('https://esq365.sharepoint.com/sites/globalonedentsu/SitePages/4koma_017.aspx',{waitUntil:'domcontentloaded'});
 await new Promise(r=>setTimeout(r,9000));
 const info=await page.evaluate(()=>({t:document.body.innerText.slice(0,900).replace(/\n+/g,' | '),imgs:[...document.images].filter(i=>i.naturalWidth>500).map(i=>i.src.slice(-60)+' '+i.naturalWidth+'x'+i.naturalHeight+' shown '+Math.round(i.getBoundingClientRect().width))}));
 console.log(JSON.stringify(info,null,1));
 process.exit(0);
})();
