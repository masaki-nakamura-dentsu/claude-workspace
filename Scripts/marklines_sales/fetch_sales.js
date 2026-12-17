// usage: node fetch_sales.js <出力xlsx>  -- aicon(9229)のMarkLinesから MarkLines_sales_data_ja.xlsx をDLして保存
const open=require('../marklines_news/cdp.js');const fs=require('fs');
(async()=>{
  const out=process.argv[2]; const LANG=process.argv[3]||'ja'; const p=await open(9229);
  try{
    await p.goto('https://www.marklines.com/'+LANG+'/vehicle_sales/');
    await p.waitFor(`document.querySelectorAll('a[href*="statistics_file"]').length>0`,20000);
    const link=await p.eval(`[...document.querySelectorAll('a[href*="statistics_file"]')].map(a=>a.href+' | '+a.innerText.trim().slice(0,40))`);
    console.log(link.join('\n'));
    const href=(link.find(l=>l.split(' | ')[0].endsWith('file=MarkLines_sales_data_'+LANG+'.xlsx'))||'').split(' | ')[0]; if(!href){console.log('NO_LINK');process.exitCode=2;return;}
    const b64=await p.eval(`fetch(${JSON.stringify(href)},{credentials:'include'}).then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.arrayBuffer()}).then(b=>{let s='';const u=new Uint8Array(b);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(s)})`);
    fs.writeFileSync(out,Buffer.from(b64,'base64')); console.log('saved',out,fs.statSync(out).size);
  } finally{ await p.close(); }
})();
