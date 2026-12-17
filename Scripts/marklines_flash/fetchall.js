// usage: node fetchall.js <year> <outdir>   (2026 = 現行ページ、それ以前は -YYYY)
const open=require('/Users/d14461/dentsuDropbox Dropbox/中村正樹/.claude-sync/Scripts/marklines_news/cdp.js');
const fs=require('fs');const [year,dir]=process.argv.slice(2);
const cs=['usa','canada','mexico','germany','uk','france','italy','spain','japan','china','korea','india','indonesia','australia'];
(async()=>{const p=await open(9229);await p.goto('https://www.marklines.com/ja/');
for(const lang of ['ja','en'])for(const c of cs){
 const suf=year==='2026'?'':'-'+year;
 const t=await p.eval(`(async()=>{const x=await fetch('/${lang}/statistics/flash_sales/automotive-sales-in-${c}-by-month${suf}');return x.status+'\\n'+await x.text()})()`);
 const i=t.indexOf('\n');fs.writeFileSync(`${dir}/${lang}_${c}_${year}.html`,t.slice(i+1));console.log(lang,c,t.slice(0,i),t.length)}
await p.close()})();
