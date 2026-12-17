// usage: node send.js  -- last_tab.txt のタブの送信ボタンを押す(本人が「送って」と言ったときだけ)
const fs=require('fs');const id=fs.readFileSync(__dirname+'/last_tab.txt','utf8').trim();
(async()=>{const ws=new WebSocket('ws://127.0.0.1:9226/devtools/page/'+id);await new Promise(r=>ws.onopen=r);
ws.onmessage=e=>{console.log(JSON.parse(e.data).result?.result?.value);process.exit(0)};
ws.send(JSON.stringify({id:1,method:'Runtime.evaluate',params:{returnByValue:true,expression:`(()=>{const t=document.querySelector('[data-tid="chat-title"]')?.innerText;if(!/共有会/.test(t))return 'WRONG_CHAT '+t;document.querySelector('[data-tid="newMessageCommands-send"]').click();return 'SENT '+t})()`}}))})();
