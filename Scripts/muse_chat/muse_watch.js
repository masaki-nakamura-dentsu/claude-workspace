// museの会話に新しい発言が出たら1行で出力する(Monitor用)。変化後20秒間変化がなければ「確定」とみなして出力。
const { chatPage, chatText } = require('./muse_lib');
const POLL = 10000; let last = null, pending = null, warned = false;
const oneLine = s => s.replace(/\s*\n\s*/g, ' ⏎ ');
(async () => {
  for (;;) {
    try {
      const p = await chatPage(); const t = await chatText(p); warned = false;
      if (last === null) last = t;
      else if (t !== last) { pending = t; }
      if (pending !== null && t === pending) {
        // 2周連続で同じ=発言が出揃った
        if (global._prev === t) {
          const add = t.startsWith(last.slice(0, 200)) ? t.slice(Math.max(0, last.length - 20)) : t.slice(-1500);
          console.log('[muse新着] ' + oneLine(add).slice(0, 1500)); last = t; pending = null;
        }
      }
      global._prev = t;
    } catch (e) { if (!warned) { console.log('[muse監視エラー] ' + e.message); warned = true; } }
    await new Promise(r => setTimeout(r, POLL));
  }
})();
