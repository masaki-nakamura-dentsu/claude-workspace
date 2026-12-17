const {run}=require('./sp_lib.js');const fs=require('fs');
(async()=>{
 const canvas=fs.readFileSync('/private/tmp/claude-503/s/520583723623/scratchpad/canvas017.html','utf8');
 const o=await run(async(canvas)=>{
  const S='https://esq365.sharepoint.com/sites/globalonedentsu';
  const dg=(await (await fetch(S+'/_api/contextinfo',{method:'POST',headers:{Accept:'application/json;odata=nometadata'},credentials:'include'})).json()).FormDigestValue;
  const J={Accept:'application/json;odata=nometadata','Content-Type':'application/json;odata=nometadata','X-RequestDigest':dg};
  const ex=await fetch(S+"/_api/web/lists/GetByTitle('サイトのページ')/items?$filter=FileLeafRef eq '4koma_017.aspx'&$select=Id",{headers:{Accept:'application/json;odata=nometadata'},credentials:'include'});
  const exj=await ex.json(); if(exj.value&&exj.value.length) return {exists:exj.value};
  const r=await fetch(S+'/_api/sitepages/pages',{method:'POST',headers:J,credentials:'include',body:JSON.stringify({PageLayoutType:'Article',Title:'4koma_017',Name:'4koma_017.aspx'})});
  const t=await r.text(); if(!r.ok) return {err:r.status,t:t.slice(0,400)};
  const pj=JSON.parse(t); const id=pj.Id;
  const banner='https://esq365.sharepoint.com/_layouts/15/getpreview.ashx?guidSite=a1f2192fcc6540e4bc07b340c68f7516&guidWeb=afca156887f3484dbca99403c459f4e6&guidFile=9f09d637f8e14c3e89c9817955a392cc&ext=jpg';
  const m=await fetch(S+`/_api/web/lists/GetByTitle('サイトのページ')/items(${id})`,{method:'POST',headers:{...J,'IF-MATCH':'*','X-HTTP-Method':'MERGE'},credentials:'include',body:JSON.stringify({CanvasContent1:canvas,BannerImageUrl:{Description:banner,Url:banner}})});
  return {id,name:pj.Name,merge:m.status,mt:(await m.text()).slice(0,300)};
 },canvas);
 console.log(JSON.stringify(o));process.exit(0);
})();
