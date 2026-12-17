const { chromium } = require('/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
exports.run=async(fn,arg)=>{
 const b=await chromium.connectOverCDP('http://127.0.0.1:9226');
 const ps=b.contexts()[0].pages();
 const page=ps.find(p=>p.url().startsWith('https://esq365.sharepoint.com/sites/globalonedentsu/SitePages/'));
 if(!page) throw new Error('no esq365 SitePages tab');
 const out=await page.evaluate(fn,arg);
 return out;
};
