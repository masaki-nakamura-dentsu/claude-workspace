// このMacにDifyキー(~/.config/dify_llm/ の画像読み取り・画像生成・Gemini・ウェブリサーチ用)を発行して保存する。設置済みのキーは触らない。
// 使い方: node setup_vision_key.js [CDPポート]   (会社dentsuアカウントのブラウザ。個人Mac=9231、会社Mac=9226)
const fs=require('fs'),os=require('os');
const {chromium}=require(os.homedir()+'/.local/share/claude-playwright/node_modules/playwright');
const dir=os.homedir()+'/.config/dify_llm';
const KEYS=[['vision.key','53cc473d-344a-4209-b67f-b5f75960a36a'],['image.key','25b6f747-f436-4b9b-92f3-8b161ba14b31'],
 ['gemini.key','e93298b2-a599-4c22-8e35-e29b6a4a35ec'],['web_gemini.key','68afefdd-3329-4ef6-9e1d-390cde5b06a0'],['web_gpt.key','22d428d9-5463-4fb2-8091-0e8a875720f9']];
(async()=>{
 const todo=KEYS.filter(([n])=>!fs.existsSync(dir+'/'+n));
 if(!todo.length){console.log('キーは設置済み');process.exit(0);}
 const b=await chromium.connectOverCDP('http://localhost:'+(process.argv[2]||9231));
 const ctx=b.contexts()[0], s=await b.newBrowserCDPSession(), wait=ctx.waitForEvent('page');
 await s.send('Target.createTarget',{url:'about:blank',background:true});
 const p=await wait; let code=1;
 try{
  await p.goto('https://console.dj-dify.dentsu.jp/apps',{timeout:60000}); await p.waitForTimeout(8000);
  const sso=p.getByRole('button',{name:/SSO/}); if(await sso.count()){await sso.first().click(); await p.waitForTimeout(15000); await p.goto('https://console.dj-dify.dentsu.jp/apps'); await p.waitForTimeout(8000);}
  code=0;
  for(const [name,app] of todo){
   const r=await p.evaluate(async app=>{
    const c=(document.cookie.match(/(?:__Host-)?csrf_token=([^;]+)/)||[])[1]||'';
    const r=await fetch(`/console/api/apps/${app}/api-keys`,{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','X-CSRF-Token':c},body:'{}'});
    return {status:r.status,token:(await r.json().catch(()=>({}))).token};
   },app);
   if(r.token){fs.mkdirSync(dir,{recursive:true,mode:0o700}); fs.writeFileSync(dir+'/'+name,r.token,{mode:0o600}); console.log(name+' を保存');}
   else {console.log(name+' 発行失敗 status='+r.status+' (Difyのログイン状態を確認)'); code=1;}
  }
 }finally{await p.close()}
 process.exit(code);
})();
