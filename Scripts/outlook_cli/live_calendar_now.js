#!/usr/bin/env node
// 今(〜+N分)に重なる予定のIDをOutlook Webの内部APIから直接取得し、JSONで標準出力する。
// 削除・キャンセル済みの予定はここに出ない。会議判定(SalesforceDL)がキャッシュの古さで誤判定しないための確認用。
// 使い方: node live_calendar_now.js [--ahead 10]  → {"ids":[...]} / 失敗時は終了コード≠0
const fs = require('fs');
const HOME = process.env.HOME;
const PORT = fs.existsSync(`${HOME}/SalesforceExport/browser_profile`) ? 9226 : 9231;
const BASE = 'https://outlook.cloud.microsoft';
const args = process.argv.slice(2);
const ahead = args.includes('--ahead') ? Number(args[args.indexOf('--ahead') + 1]) : 10;

async function captureToken() {
  const t = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl);
  let auth = null, id = 0;
  const send = (m, p = {}) => ws.send(JSON.stringify({ id: ++id, method: m, params: p }));
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.method === 'Network.requestWillBeSentExtraInfo' && !auth) {
      const a = m.params.headers.authorization || m.params.headers.Authorization;
      if (a && a.startsWith('Bearer ')) auth = a;
    }
  };
  await new Promise((r) => (ws.onopen = r));
  send('Network.enable'); send('Page.enable'); send('Page.navigate', { url: `${BASE}/mail/` });
  for (let i = 0; i < 60 && !auth; i++) await new Promise((r) => setTimeout(r, 500));
  ws.close();
  await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`).catch(() => {});
  return auth;
}

(async () => {
  const auth = await captureToken();
  if (!auth) { console.error('token取得失敗'); process.exit(2); }
  const s = new Date().toISOString(), e = new Date(Date.now() + ahead * 60000).toISOString();
  const url = `${BASE}/api/v2.0/me/calendarview?startDateTime=${s}&endDateTime=${e}&$top=100&$select=Id,IsCancelled`;
  const r = await fetch(url, { headers: { Authorization: auth, Accept: 'application/json' } });
  if (!r.ok) { console.error('HTTP', r.status); process.exit(3); }
  const j = await r.json();
  console.log(JSON.stringify({ ids: (j.value || []).filter((v) => !v.IsCancelled).map((v) => v.Id) }));
})().catch((e) => { console.error(e.message); process.exit(1); });
