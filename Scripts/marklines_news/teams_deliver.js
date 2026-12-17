// usage: node teams_deliver.js [--send] [--create] <chat名(複数人は「,」区切り=グループ)> <文面.txt> <添付>  -- d.co.jpブラウザ(9226)のTeamsで宛先チャットに文面+添付を入れ、--send なら送信する。
// 宛先チャット名の一致・添付の表示を確認できなければ送信しない(誤送信防止)。
const fs=require('fs');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const SEND=process.argv.includes('--send'), CREATE=process.argv.includes('--create'); const [CHAT,TXTF,...FILES]=process.argv.slice(2).filter(a=>!a.startsWith('--')); const NAMES=CHAT.split(',').map(x=>x.trim()).filter(Boolean); const TXT=fs.readFileSync(TXTF,'utf8').trim();
(async()=>{
  const t=await (await fetch('http://127.0.0.1:'+(process.env.TEAMS_PORT||9226)+'/json/new?about:blank',{method:'PUT'})).json();
  const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
  let id=0;const pend={},evs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id];}else evs.push(m)};
  const send=(method,params={})=>new Promise(res=>{const i=++id;pend[i]=res;ws.send(JSON.stringify({id:i,method,params}));});
  const ev=async e=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.result.value;
  try{
    await send('Page.enable');await send('Runtime.enable');await send('DOM.enable');
    await send('Page.navigate',{url:'https://teams.cloud.microsoft/'});
    let ok=false;for(let i=0;i<60;i++){await sleep(2000);ok=await ev(`!!document.querySelector('[data-tid="simple-collab-dnd-rail"]')`);if(ok)break;}
    await sleep(3000);
    const findChat=()=>ev(`(()=>{const N=${JSON.stringify(NAMES)};const m=[...document.querySelectorAll('[data-tid="simple-collab-dnd-rail"] [role="treeitem"]')].filter(e=>!e.querySelector('[role="treeitem"]')).find(e=>N.every(n=>e.innerText.includes(n)));if(m){m.click();return 1}return 0})()`);
    let c=0;for(let k=0;k<20&&!c;k++){c=await findChat();if(!c)await sleep(3000);}  // 再起動直後などレールの読込が遅い場合に備え最大60秒待つ
    let created=false;
    if(!c&&CREATE){ // 新規チャット(グループ)を作る
      await ev(`(()=>{const b=[...document.querySelectorAll('button,[role=button]')].find(b=>/^新しいメッセージ$/.test((b.getAttribute('aria-label')||'')+(b.innerText||'')));b&&b.click()})()`);
      await sleep(3000);
      for(const n of NAMES){
        await ev(`document.querySelector('[data-tid="people-picker-search"]').focus()`);
        await send('Input.insertText',{text:n}); await sleep(3500);
        const picked=await ev(`(()=>{const o=[...document.querySelectorAll('[role="option"],[role="listitem"],[data-tid*="suggestion"],[data-tid*="people-picker"] li')].filter(e=>e.innerText.includes(${JSON.stringify(n)}));if(!o.length)return 'NONE';const e=o[0];e.click();return e.innerText.split('\\n')[0]})()`);
        console.log('pick',n,'=>',picked); if(picked==='NONE'){console.log('PICK_FAILED 中止');return;}
        await sleep(1500);
      }
      const chips=await ev(`document.querySelector('[data-tid="people-picker-search"]')?.closest('div[class]')?.parentElement?.innerText||''`);
      console.log('chips',chips.replace(/\n/g,' ').slice(0,200));
      created=true; c=1;
    }
    if(!c){console.log('CHAT_NOT_FOUND');return;}
    let title='';
    if(!created){
    for(let i=0;i<30;i++){await sleep(1000);title=await ev(`(document.querySelector('[data-tid="chat-title"]')?.innerText||[...document.querySelectorAll('h1,h2')].map(e=>e.innerText).join(' '))`);if(NAMES.every(n=>title.includes(n)))break;}
    await sleep(2000);title=await ev(`(document.querySelector('[data-tid="chat-title"]')?.innerText||[...document.querySelectorAll('h1,h2')].map(e=>e.innerText).join(' '))`);
    console.log('chat:',title);
    if(!NAMES.every(n=>title.includes(n))){console.log('WRONG_CHAT 中止');return;}
    }
    await ev(`document.querySelector('[data-tid="ckeditor"]').focus()`);  // 前回の下書きが残っていれば消す
    for(const ty of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type:ty,key:'a',code:'KeyA',windowsVirtualKeyCode:65,modifiers:4});
    for(const ty of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type:ty,key:'Backspace',code:'Backspace',windowsVirtualKeyCode:8});
    await sleep(800);
    for(let k=0;k<5;k++){ const r=await ev(`(()=>{const b=document.querySelector('[data-tid="file-well"] [aria-label="添付ファイルを削除"]')||[...document.querySelectorAll('[aria-label="添付ファイルを削除"]')][0];if(!b)return 0;b.click();return 1})()`); if(!r)break; await sleep(800); }  // 残っている前回の添付を外す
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
    const HTMLF=(process.argv.find(a=>a.startsWith('--html='))||'').slice(7);
    if(HTMLF){ // コピペ用本文(太字などの書式つき)をHTMLのまま貼り付ける
      for(let k=0;k<2;k++) for(const ty of ['keyDown','keyUp']) await send('Input.dispatchKeyEvent',{type:ty,key:'Enter',code:'Enter',windowsVirtualKeyCode:13,modifiers:8});
      const H=fs.readFileSync(HTMLF,'utf8'), P=fs.existsSync(HTMLF.replace(/\.html$/,'.txt'))?fs.readFileSync(HTMLF.replace(/\.html$/,'.txt'),'utf8'):'';
      console.log('PASTE',await ev(`(()=>{const ed=document.querySelector('[data-tid="ckeditor"]');ed.focus();const dt=new DataTransfer();dt.setData('text/html',${JSON.stringify(H)});dt.setData('text/plain',${JSON.stringify(P)});ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true}));return 'ok'})()`));
      await sleep(3000);
      console.log('EDITOR strong=',await ev(`document.querySelector('[data-tid="ckeditor"]').querySelectorAll('strong,b').length`),'li=',await ev(`document.querySelector('[data-tid="ckeditor"]').querySelectorAll('li').length`),'len=',await ev(`document.querySelector('[data-tid="ckeditor"]').innerText.length`));
    }
    await sleep(1500);
    const att=await ev(`document.querySelector('[data-tid="file-well"]')?.innerText||''`);
    const base=require('path').basename(FILES[0]||'');
    console.log('ATTACH',att);
    if(SEND){
      if(FILES.length && !att.includes(base.slice(0,12))){console.log('NO_ATTACH 送信中止');process.exitCode=3;return;}
      const ttl=await ev(`(document.querySelector('[data-tid="chat-title"]')?.innerText||[...document.querySelectorAll('h1,h2')].map(e=>e.innerText).join(' '))`);
      if(!created&&!NAMES.every(n=>ttl.includes(n))){console.log('WRONG_CHAT 送信中止');process.exitCode=3;return;}
      const MK=lines.find(l=>l.trim())||'';const cnt=()=>ev(`[...document.querySelectorAll('[data-tid="chat-pane-message"]')].filter(e=>e.innerText.includes(${JSON.stringify(MK.slice(0,20))})).length`);const n0=await cnt();
      console.log('SENDCLICK',await ev(`(()=>{const b=document.querySelector('[data-tid="newMessageCommands-send"]')||document.querySelector('[data-tid="sendMessageCommands-send"]');if(!b)return 'NO_BUTTON';b.click();return 'ok'})()`));
      await sleep(5000);
      const left=await ev(`document.querySelector('[data-tid="ckeditor"]').innerText.trim().length`);
      const last=await ev(`[...document.querySelectorAll('[data-tid="chat-pane-message"]')].slice(-1)[0]?.innerText.slice(0,80)||''`);
      console.log('SENT? 入力欄残り文字数',left,'| 最新メッセージ',last.replace(/\n/g,' '));
      let n1=n0;for(let i=0;i<30&&n1<=n0;i++){await sleep(1000);n1=await cnt();}
      console.log('POSTED?',n0,'->',n1);
      if(left>0||n1<=n0){console.log('NOT_POSTED');process.exitCode=3;}
    } else console.log('DRAFT_ONLY');
    console.log('TAB',t.id);
  }catch(e){console.log('ERR',e.message)}finally{if(SEND||process.env.CLOSE_TAB)await fetch('http://127.0.0.1:'+(process.env.TEAMS_PORT||9226)+'/json/close/'+t.id).catch(()=>{});process.exit()}
})();
