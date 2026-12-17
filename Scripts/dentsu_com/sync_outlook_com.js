#!/usr/bin/env node
// dentsu.com(旧masaki.nakamura@dentsu.com)の受信トレイを ~/OutlookExport/parsed_emails_com.jsonl に追記蓄積する。
// 重複は subject|from|date で判定。最新N件(既定60)を毎回走査。
process.env.OUTLOOK_ACCOUNT = 'com';
const fs = require('fs');
const path = require('path');
const lib = require(path.join(__dirname, '..', 'outlook_cli', 'lib'));
const OUT = `${process.env.HOME}/OutlookExport/parsed_emails_com.jsonl`;
const LIMIT = parseInt(process.argv[2] || '60', 10);
(async () => {
  const seen = new Set();
  if (fs.existsSync(OUT)) for (const l of fs.readFileSync(OUT, 'utf8').split('\n')) {
    if (!l.trim()) continue; try { const d = JSON.parse(l); seen.add(`${d.subject}|${d.from}|${d.date}`); } catch {}
  }
  const { page } = await lib.connect();
  await lib.ensureLoggedIn(page);
  await lib.clearSearch(page);
  const n = Math.min((await lib.listMessageItems(page)).length, LIMIT);
  let added = 0;
  for (let i = 0; i < n; i++) {
    try {
      await lib.openMessageAt(page, i);
      const m = await lib.readOpenMessage(page);
      const key = `${m.subject}|${m.from}|${m.date}`;
      if (seen.has(key)) continue;
      seen.add(key);
      fs.appendFileSync(OUT, JSON.stringify({ account: 'dentsu.com', folder: 'Inbox', subject: m.subject, from: m.from, date: m.date, body: m.body, captured: new Date().toISOString() }) + '\n');
      added++;
    } catch (e) { console.error(`[${i}] skip: ${e.message}`); }
  }
  console.log(`${new Date().toISOString()} scanned=${n} added=${added} total=${seen.size}`);
  process.exit(0);
})().catch(e => { console.error('エラー:', e.message); process.exit(1); });
