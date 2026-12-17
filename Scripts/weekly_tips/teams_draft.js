// usage: node teams_draft.js <chat名> <文面.md> [添付...]  -- 9226のTeamsで入力欄に文面+添付を入れる。送信はしない。
const fs=require('fs');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const [,,CHAT,TXTF,...FILES]=process.argv; const TXT=fs.readFileSync(TXTF,'utf8').trim();
(async()=>{
  const t=await (await fetch('http://127.0.0.1:9226/json/new?about:blank',{method:'PUT'})).json();
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0;const pend={},evs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id];}else evs.push(m)};
  const send=(method,params={})=>new Promise(res=>{const i=++id;pend[i]=res;ws.send(JSON.stringify({id:i,method,params}));});
  const ev=async e=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.result.value;
  try{
    await send('Page.enable');await send('Runtime.enable');await send('DOM.enable');
    await send('Page.navigate',{url:'https://teams.cloud.microsoft/'});
    let ok=false;for(let i=0;i<60;i++){await sleep(2000);ok=await ev(`!!document.querySelector('[data-tid="simple-collab-dnd-rail"]')`);if(ok)break;}
    await sleep(3000);
    const c=await ev(`(()=>{const m=[...document.querySelectorAll('[data-tid="simple-collab-dnd-rail"] [role="treeitem"]')].filter(e=>!e.querySelector('[role="treeitem"]')).find(e=>e.innerText.includes(${JSON.stringify(CHAT)}));if(m){m.click();return 1}return 0})()`);
    if(!c){console.log('CHAT_NOT_FOUND');return;}
    let title='';for(let i=0;i<30;i++){await sleep(1000);title=await ev(`document.querySelector('[data-tid="chat-title"]')?.innerText||''`);if(title.includes(CHAT))break;}
    await sleep(2000);title=await ev(`document.querySelector('[data-tid="chat-title"]')?.innerText||''`);
    console.log('chat:',title);
    if(!title.includes(CHAT)){console.log('WRONG_CHAT 中止');return;}
    await ev(`document.querySelector('[data-tid="ckeditor"]').focus()`);  // 前回の下書きが残っていれば消す
    for(const ty of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type:ty,key:'a',code:'KeyA',windowsVirtualKeyCode:65,modifiers:4});
    for(const ty of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type:ty,key:'Backspace',code:'Backspace',windowsVirtualKeyCode:8});
    await sleep(800);
    if(FILES.length){
      await send('Page.setInterceptFileChooserDialog',{enabled:true});
      const click=async sel=>{const r=await ev(`(()=>{const e=${sel};if(!e)return null;const b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]})()`);if(!r)return false;
        for(const ty of ['mouseMoved','mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type:ty,x:r[0],y:r[1],button:'left',clickCount:1});return true};
      await click(`document.querySelector('[data-tid="sendMessageCommands-FilePicker"]')||document.querySelector('[data-tid="newMessageCommands-FilePicker"]')`);
      await sleep(1500);
      await click(`[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&/このデバイスからアップロード/.test(e.innerText||''))[0]`);
      for(let i=0;i<20&&!evs.find(m=>m.method==='Page.fileChooserOpened');i++)await sleep(500);
      const fc=evs.find(m=>m.method==='Page.fileChooserOpened');
      if(!fc){console.log('NO_FILECHOOSER');}else{
        await send('DOM.setFileInputFiles',{files:FILES,backendNodeId:fc.params.backendNodeId});
        await sleep(8000);
      }
    }
    await ev(`document.querySelector('[data-tid="ckeditor"]').focus()`);
    const lines=TXT.split('\n');
    for(let i=0;i<lines.length;i++){
      if(lines[i]) await send('Input.insertText',{text:lines[i]});
      if(i<lines.length-1) for(const ty of ['keyDown','keyUp']) await send('Input.dispatchKeyEvent',{type:ty,key:'Enter',code:'Enter',windowsVirtualKeyCode:13,modifiers:8});
    }
    await sleep(1500);
    console.log('TAB',t.id);
    console.log('TEXT',(await ev(`document.querySelector('[data-tid="ckeditor"]').innerText`)).slice(0,120));
    console.log('ATTACH',await ev(`[...document.querySelectorAll('[data-tid*="attachment"],[data-tid*="file-card"],[class*="attachment"]')].map(e=>e.innerText.split('\\n')[0]).filter(Boolean).slice(0,6).join(' | ')`));
    fs.writeFileSync(__dirname+'/last_tab.txt',t.id);
  }catch(e){console.log('ERR',e.message)}finally{process.exit(0)}
})();
