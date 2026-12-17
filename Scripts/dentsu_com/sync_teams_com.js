#!/usr/bin/env node
// dentsu.com側Teams(9233)の各チャットを ~/TeamsExport/data/teams_messages_com.jsonl に追記蓄積。重複は chat|mid。
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = `${process.env.HOME}/TeamsExport/data/teams_messages_com.jsonl`;
const MAX_SCROLL = parseInt(process.argv[2] || '10', 10);
const SKIP = /^(Copilot|下書き|すべてのチームを表示する)/;
(async () => {
  const seen = new Set();
  if (fs.existsSync(OUT)) for (const l of fs.readFileSync(OUT, 'utf8').split('\n')) { if (!l.trim()) continue; try { const d = JSON.parse(l); seen.add(`${d.chat}|${d.mid}`); } catch {} }
  const b = await chromium.connectOverCDP('http://127.0.0.1:9233');
  const ctx = b.contexts()[0];
  const page = await ctx.newPage();
  let added = 0, chatsN = 0;
  try {
    await page.goto('https://teams.cloud.microsoft/', { waitUntil: 'domcontentloaded' });
    await page.waitForSelector('[data-tid="simple-collab-dnd-rail"]', { timeout: 60000 });
    await page.waitForTimeout(4000);
    const chats = await page.evaluate(() => {
      const root = document.querySelector('[data-tid="simple-collab-dnd-rail"]');
      const leaves = Array.from(root.querySelectorAll('[role="treeitem"]')).filter(e => !e.querySelector('[role="treeitem"]'));
      leaves.forEach((e, i) => e.setAttribute('data-scrape-index', String(i)));
      return leaves.map((e, i) => ({ i, name: (e.innerText || '').split('\n')[0].slice(0, 200) }));
    });
    for (const c of chats) {
      if (SKIP.test(c.name)) continue;
      try { await page.locator(`[data-scrape-index="${c.i}"]`).click({ timeout: 10000 }); } catch { continue; }
      await page.waitForTimeout(2500);
      try { await page.waitForSelector('[data-tid="chat-pane-message"]', { timeout: 12000 }); } catch { continue; }
      chatsN++;
      const got = new Map(); let stagnant = 0;
      for (let s = 0; s < MAX_SCROLL; s++) {
        const msgs = await page.evaluate(() => Array.from(document.querySelectorAll('[data-tid="chat-pane-message"]')).map(el => {
          const a = el.querySelector('[data-tid="message-author-name"]'); const ct = el.querySelector('[id^="content-"]');
          return { mid: el.getAttribute('data-mid'), author: a ? a.textContent : null, text: ct ? (ct.getAttribute('aria-label') || ct.innerText || '') : '' };
        }));
        const before = got.size;
        msgs.forEach(m => { if (m.mid) got.set(m.mid, m); });
        const allKnown = msgs.length && msgs.every(m => seen.has(`${c.name}|${m.mid}`));
        if (allKnown) break;
        stagnant = got.size === before ? stagnant + 1 : 0;
        if (stagnant >= 2) break;
        await page.evaluate(() => { const el = document.querySelector('[data-tid="message-pane-list-viewport"]') || document.querySelector('[data-tid="message-pane-body"]'); if (el) el.scrollTop = 0; });
        await page.waitForTimeout(1800);
      }
      for (const m of got.values()) {
        const key = `${c.name}|${m.mid}`; if (seen.has(key)) continue; seen.add(key);
        const dt = new Date(parseInt(m.mid, 10));
        fs.appendFileSync(OUT, JSON.stringify({ account: 'dentsu.com', chat: c.name, mid: m.mid, author: m.author, date: isNaN(dt) ? null : dt.toISOString(), text: m.text }) + '\n');
        added++;
      }
    }
  } finally { await page.close().catch(() => {}); await b.close().catch(() => {}); }
  console.log(`${new Date().toISOString()} chats=${chatsN} added=${added} total=${seen.size}`);
  process.exit(0);
})().catch(e => { console.error('エラー:', e.message); process.exit(1); });
