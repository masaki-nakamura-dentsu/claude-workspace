#!/usr/bin/env node
// Outlook Web 内部API(/api/v2.0/me/messages)で parsed_emails.jsonl の取りこぼしを補う。
// 既存の Power Automate→OneDrive→sync_power_automate_export.py 経路は残し、これは補助。
// 重複は message_id(= Exchange の Id、sync側と同じ値)で除く。読み取り専用(メールは変更しない)。
// 使い方: node api_gapfill.js [--since YYYY-MM-DD] [--dry-run]
//   既定: jsonl の最新日付の2日前から。memory: outlook_web_internal_api_probe_20261103
const fs = require('fs');
const readline = require('readline');

const HOME = process.env.HOME;
const IS_D14461 = fs.existsSync(`${HOME}/SalesforceExport/browser_profile`);
const PORT = IS_D14461 ? 9226 : 9231; // 会社アカウントのブラウザ(memory browser_account_routing)
const OUT = `${HOME}/OutlookExport/parsed_emails.jsonl`;
const BASE = 'https://outlook.cloud.microsoft';
const FOLDERS = [['Inbox', 'inbox'], ['SentItems', 'sentitems']];

const args = process.argv.slice(2);
const dryRun = args.includes('--dry-run');
const sinceArg = args.includes('--since') ? args[args.indexOf('--since') + 1] : null;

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
  send('Network.enable'); send('Page.enable');
  send('Page.navigate', { url: `${BASE}/mail/` });
  for (let i = 0; i < 60 && !auth; i++) await new Promise((r) => setTimeout(r, 500));
  ws.close();
  await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`).catch(() => {}); // 自分が開いたタブは閉じる
  return auth;
}

async function loadExisting() {
  const ids = new Set(); let maxDate = '';
  if (!fs.existsSync(OUT)) return { ids, maxDate };
  const rl = readline.createInterface({ input: fs.createReadStream(OUT, 'utf8'), crlfDelay: Infinity });
  for await (const line of rl) {
    if (!line) continue;
    try { const d = JSON.parse(line); ids.add(d.message_id || d.file); if (d.date > maxDate) maxDate = d.date; } catch {}
  }
  return { ids, maxDate };
}

const fmt = (rs) => (rs || []).map((r) => {
  const e = r.EmailAddress || {};
  return e.Name && e.Name !== e.Address ? `${e.Name} <${e.Address}>` : (e.Address || '');
}).join(', ');

(async () => {
  const { ids, maxDate } = await loadExisting();
  const since = sinceArg ? new Date(sinceArg + 'T00:00:00Z')
    : new Date(new Date(maxDate || '2026-01-01').getTime() - 2 * 86400000);
  console.log(`既存 ${ids.size} 件 / 最新 ${maxDate} / 取得開始 ${since.toISOString()}${dryRun ? ' (dry-run)' : ''}`);

  const auth = await captureToken();
  if (!auth) { console.error('トークンを取得できません(Outlookにログインしているか確認)'); process.exit(2); }
  const H = { Authorization: auth, Accept: 'application/json', Prefer: 'outlook.body-content-type="text"' };

  let added = 0;
  for (const [label, folder] of FOLDERS) {
    let url = `${BASE}/api/v2.0/me/mailfolders/${folder}/messages?$top=100&$filter=ReceivedDateTime ge ${since.toISOString()}`
      + `&$select=Subject,From,ToRecipients,CcRecipients,ReceivedDateTime,Body&$orderby=ReceivedDateTime desc`;
    while (url) {
      const r = await fetch(url, { headers: H });
      if (!r.ok) { console.error(label, 'HTTP', r.status); process.exit(3); }
      const j = await r.json();
      const rows = [];
      for (const m of j.value || []) {
        if (ids.has(m.Id)) continue;
        ids.add(m.Id);
        rows.push(JSON.stringify({
          file: m.Id, folder: label, subject: m.Subject || '',
          from: (m.From && m.From.EmailAddress && m.From.EmailAddress.Address) || '',
          to: fmt(m.ToRecipients), cc: fmt(m.CcRecipients),
          date: String(m.ReceivedDateTime).replace('Z', '+00:00'),
          body: (m.Body && m.Body.Content) || '', message_id: m.Id,
        }));
      }
      if (rows.length && !dryRun) fs.appendFileSync(OUT, rows.join('\n') + '\n');
      added += rows.length;
      url = j['@odata.nextLink'] || null;
    }
    console.log(`${label}: 累計追加 ${added}`);
  }
  console.log(dryRun ? `追加予定 ${added} 件(書き込みなし)` : `追加 ${added} 件`);
  process.exit(0);
})();
