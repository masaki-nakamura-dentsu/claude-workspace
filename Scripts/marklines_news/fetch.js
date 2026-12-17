// マークラインズ(日本語)の新着ニュースを取得して保存する。aicon(9229)ブラウザの新しいタブを使い、終わったら閉じる。
// 使い方: node fetch.js [--days N=3] [--date YYYYMMDD]   保存先: $MLN_OUT(既定 ~/MarklinesNews)/raw/YYYYMMDD.jsonl
const open = require('./cdp.js');
const fs = require('fs'), path = require('path');
const HOME = process.env.HOME, OUT = process.env.MLN_OUT || path.join(HOME, 'MarklinesNews');
const PORT = +(process.env.MLN_PORT || 9229);
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
const DAYS = +(arg('--days') || 3), ONE = arg('--date');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const log = m => console.log(`[${new Date().toLocaleString('ja-JP')}] ${m}`);
const ymd = s => { const m = s.match(/(\d{4})年(\d{2})月(\d{2})日/); return m ? m[1] + m[2] + m[3] : null; };
const today = new Date();
const fmt = d => `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
const since = ONE || fmt(new Date(today.getTime() - (DAYS - 1) * 864e5));
const until = ONE || '99999999';

const listJs = () => {
  const re = /\d{4}年\d{2}月\d{2}日/, seen = new Map();
  document.querySelectorAll('a[href^="/ja/news/"]').forEach(a => {
    const m = a.getAttribute('href').match(/^\/ja\/news\/(\d+)/); if (!m || !a.innerText.trim()) return;
    let n = a, d = null;
    for (let i = 0; i < 6 && n; i++, n = n.parentElement) { const t = n.innerText || ''; const x = t.match(re); if (x && t.length < 1500) { d = x[0]; break; } }
    if (!seen.has(m[1])) seen.set(m[1], { id: m[1], title: a.innerText.trim().split('\n')[0], dateText: d });
  });
  return [...seen.values()];
};
const articleJs = () => {
  const mc = document.querySelector('.main-contents'); if (!mc) return null;
  const t = mc.innerText;
  const h1 = (document.querySelector('h1') || {}).innerText || '';
  const di = t.search(/\d{4}年\d{2}月\d{2}日\([月火水木金土日]\)/);
  let end = t.indexOf('\n関連ニュース'); if (end < 0) end = t.indexOf('\n最新の注目ニュース');
  const body = t.slice(Math.max(di, 0), end > di ? end : undefined);
  const q = s => [...document.querySelectorAll(s)].map(a => a.innerText.trim()).filter(Boolean);
  return { title: h1.trim(), body: body.trim(), tags: [...new Set(q('.main-contents a[href*="/news/tag/"]'))].slice(0, 15), nations: [...new Set(q('.main-contents a[href*="nations"]'))] };
};

async function listPage(p, n) {
  await p.goto(`https://www.marklines.com/ja/news/latest?page=${n}`);
  const u = await p.eval('location.href'); console.log('page', n, u);
  if (/\/members\/login|portal_top/.test(u)) throw new Error('LOGIN_REQUIRED');
  if (!await p.waitFor(`!!document.querySelector('a[href^="/ja/news/"]')`, 15000)) return [];
  await sleep(1500); return p.eval(`(${listJs})()`);
}
async function article(p, id) {
  await p.goto(`https://www.marklines.com/ja/news/${id}`);
  if (!await p.waitFor(`!!document.querySelector('.main-contents')`, 20000)) throw new Error('no main');
  return p.eval(`(${articleJs})()`);
}
(async () => {
  fs.mkdirSync(path.join(OUT, 'raw'), { recursive: true });
  const p = await open(PORT);
  try {
    const items = []; let stop = false;
    for (let n = 1; n <= 60 && !stop; n++) {
      const rows = await listPage(p, n); if (!rows.length) break;
      for (const r of rows) { r.date = ymd(r.dateText || ''); if (r.date && (r.date < since || r.date > until)) continue; items.push(r); }
      const dates = rows.map(r => ymd(r.dateText || '')).filter(Boolean);
      if (dates.length && Math.max(...dates) < since) stop = true;
      await sleep(800);
    }
    log(`list: ${items.length} items`);
    const byDay = {};
    for (const it of items) (byDay[it.date || 'unknown'] ||= []).push(it);
    for (const [day, arr] of Object.entries(byDay)) {
      const f = path.join(OUT, 'raw', `${day}.jsonl`);
      const have = new Set(fs.existsSync(f) ? fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l).id) : []);
      let add = 0;
      for (const it of arr) {
        if (have.has(it.id)) continue;
        let a; for (let k = 0; k < 3; k++) { try { a = await article(p, it.id); break; } catch (e) { await sleep(2000); } }
        if (!a || !a.body) { log(`skip ${it.id} (no body)`); continue; }
        fs.appendFileSync(f, JSON.stringify({ id: it.id, url: `https://www.marklines.com/ja/news/${it.id}`, date: day, title: a.title || it.title, tags: a.tags, nations: a.nations, body: a.body, fetchedAt: new Date().toISOString() }) + '\n');
        add++; await sleep(700);
      }
      log(`${day}: +${add} (total ${have.size + add})`);
    }
  } finally { await p.close(); }
  process.exit(0);
})().catch(e => { console.error('ERROR', e.message); process.exit(1); });
