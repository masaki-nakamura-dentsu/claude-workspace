const {run}=require('./sp_lib.js');const fs=require('fs');
(async()=>{
 const files=['017_full.jpg','017_panel1.jpg'].map(f=>({n:f,b:fs.readFileSync('/private/tmp/claude-503/s/520583723623/scratchpad/'+f).toString('base64')}));
 const o=await run(async(files)=>{
  const S='https://esq365.sharepoint.com/sites/globalonedentsu', SR='/sites/globalonedentsu';
  const dg=(await (await fetch(S+'/_api/contextinfo',{method:'POST',headers:{Accept:'application/json;odata=nometadata'},credentials:'include'})).json()).FormDigestValue;
  const H={Accept:'application/json;odata=nometadata','X-RequestDigest':dg};
  const res=[];
  // folder
  const fr=await fetch(S+`/_api/web/folders/add('${SR}/SiteAssets/SitePages/4koma_017')`,{method:'POST',headers:H,credentials:'include'});
  res.push(['folder',fr.status]);
  for(const f of files){
    const bin=Uint8Array.from(atob(f.b),c=>c.charCodeAt(0));
    const r=await fetch(S+`/_api/web/GetFolderByServerRelativeUrl('${SR}/SiteAssets/SitePages/4koma_017')/Files/add(url='${f.n.replace('017_','017_')}',overwrite=false)?$select=UniqueId,ServerRelativeUrl`,{method:'POST',headers:{...H,'Content-Type':'application/octet-stream'},body:bin,credentials:'include'});
    res.push([f.n,r.status,(await r.text()).slice(0,300)]);
  }
  return res;
 },files);
 console.log(JSON.stringify(o,null,1));process.exit(0);
})();
