// 生CDPの最小クライアント。playwright connectOverCDP が固まる(タブ多数時)ことがあるため、こちらを使う。
// 使い方: const open=require('./cdp.js'); const p=await open(9229); await p.goto(url); await p.eval('...'); await p.close();
module.exports = async function open(port = 9229) {
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  let id = 0; const pend = {};
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
  const send = (method, params = {}) => new Promise(res => { const i = ++id; pend[i] = res; ws.send(JSON.stringify({ id: i, method, params })); });
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const ev = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
    if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 300));
    return r.result.result.value;
  };
  return {
    sleep, eval: ev,
    async goto(url, timeout = 40000) {
      await send('Page.enable'); await send('Page.navigate', { url });
      const t0 = Date.now(); await sleep(800);
      while (Date.now() - t0 < timeout) { if (await ev('document.readyState').catch(() => '') !== 'loading') break; await sleep(500); }
    },
    async waitFor(cond, timeout = 20000) { const t0 = Date.now(); while (Date.now() - t0 < timeout) { if (await ev(cond).catch(() => false)) return true; await sleep(500); } return false; },
    async close() { try { await fetch(`http://127.0.0.1:${port}/json/close/${t.id}`); } catch {} try { ws.close(); } catch {} },
  };
};
