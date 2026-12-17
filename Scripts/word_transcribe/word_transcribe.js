const { chromium } = require('playwright'); const fs=require('fs');
const { newTab } = require(require("path").join(__dirname, "..", "browser_common", "newtab"));
(async()=>{
  const [file,out]=process.argv.slice(2); const port=process.env.PORT||9226;
  const b=await chromium.connectOverCDP('http://localhost:'+port); const ctx=b.contexts()[0];
  let p=ctx.pages().find(x=>x.url().includes('doc2.aspx'));
  if(!p){ p=await newTab(ctx); await p.goto('https://word.cloud.microsoft/',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
    const [np]=await Promise.all([ctx.waitForEvent('page',{timeout:20000}).catch(()=>null), p.getByText('白紙のドキュメントを作成').first().click()]); p=np||p; await p.waitForTimeout(15000); }
  const find=async()=>{for(const f of p.frames()){ if(await f.locator('text=音声をアップロード').count().catch(()=>0)) return f;}};
  const click=async(fn)=>{for(const f of p.frames()){ if(await fn(f)) return true;} return false;};
  let fr=await find();
  if(!fr){ // 既存トランスクリプトがあれば新規に
    await click(async f=>{const n=f.locator('button:has-text("新規トランスクリプト")'); if(await n.count().catch(()=>0)){await n.first().click();return true;}});
    await p.waitForTimeout(2000);
    await click(async f=>{const o=f.getByRole('button',{name:'OK',exact:true}); if(await o.count().catch(()=>0)){await o.first().click();return true;}});
    await p.waitForTimeout(3000); fr=await find(); }
  if(!fr){ await p.keyboard.press('Escape');
    await click(async f=>{const m=f.locator('button[aria-label="ディクテーション その他のオプションの表示"]'); if(await m.count().catch(()=>0)){await m.first().click();return true;}});
    await p.waitForTimeout(1200);
    await click(async f=>{const t=f.getByText('トランスクリプト',{exact:true}).locator('visible=true'); if(await t.count().catch(()=>0)){await t.first().click();return true;}});
    await p.waitForTimeout(5000); fr=await find(); }
  if(!fr) throw new Error('アップロードUIが見つからない');
  const [fc]=await Promise.all([p.waitForEvent('filechooser',{timeout:15000}), fr.locator('text=音声をアップロード').first().click()]);
  await fc.setFiles(file,{timeout:300000});
  const t0=Date.now(); const base=require('path').basename(file).replace(/\.[^.]+$/,'');
  while(Date.now()-t0<90*60*1000){
    await new Promise(r=>setTimeout(r,30000));
    for(const f of p.frames()){ const t=await f.evaluate(()=>document.body.innerText).catch(()=>''); if(t.includes(base)&&/\d\d:\d\d:\d\d\s*\n\s*話者/.test(t)){
      const L=t.split('\n').map(s=>s.trim()).filter(Boolean),o=[]; for(let i=0;i<L.length;){ if(/^\d\d:\d\d:\d\d$/.test(L[i])&&/^話者 \d+$/.test(L[i+1]||'')){o.push({time:L[i],spk:L[i+1],text:L[i+2]||''});i+=3;} else i++; }
      fs.writeFileSync(out,JSON.stringify(o)); console.log('DONE',o.length,'items',o.at(-1)?.time); process.exit(0);} }
  }
  console.error('TIMEOUT'); process.exit(2);
})();
