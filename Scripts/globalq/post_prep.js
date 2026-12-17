#!/usr/bin/env node
// Global Q 告知投稿の「投稿直前まで」準備(スクリーンショット不使用・DOMテキストで検証・投稿ボタンは押さない)
// 使い方: node post_prep.js config.json [teams|viva|both]
// config.json: {"subject":"4コマ漫画「題」が公開されました","lines":["本文1行目","",...],"url":"https://...aspx","image":"/abs/path/banner.jpg",
//   "viva_title":"🌏️ 4コマ漫画「題」が公開されました 🌏️"}   ※Viva本文は viva_title + 空行 + lines
// 前提: Teams=会社Mac共有ブラウザ9226(GBCチーム「一般」)、Viva=Global Q名義ブラウザ9232(未起動なら先に起動しログイン確認)
//   open -na "Google Chrome" --args --remote-debugging-port=9232 --user-data-dir="$HOME/.chrome-profiles/globalq-bot" https://engage.cloud.microsoft/
// 出力はJSON(件名/本文先頭/添付数/名義)。ユーザーが画面で最終確認して投稿ボタンを押す。
const { chromium } = require('/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
const { newTab } = require(require("path").join(__dirname, "..", "browser_common", "newtab"));
const fs = require('fs');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const which = process.argv[3] || 'both';
const GBC_GENERAL = 'ChannelConversation|19:69612a9e85ef4a4f98f20c7f42a508ec@thread.skype'; // GBCチーム「一般」
const typeLines = async (p, lines) => { for (const l of lines) { if (l) await p.keyboard.insertText(l); await p.keyboard.press('Enter'); } };

async function teams(b) {
  const ctx = b.contexts()[0];
  let p = ctx.pages().find(x => x.url().includes('teams.cloud') && /GBC \| 一般/.test(x.url() ? '' : '')) ;
  // 既存タブはタイトルで特定(順序が変わるので index は使わない)
  for (const x of ctx.pages()) { if (x.url().includes('teams.cloud') && (await x.title()).includes('GBC | 一般')) { p = x; break; } }
  if (!p || !p.url().includes('teams.cloud')) { p = await newTab(ctx); await p.setViewportSize({ width: 1500, height: 950 }); await p.goto('https://teams.cloud.microsoft/v2/', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000); }
  const subj = p.getByPlaceholder('件名を追加');
  if (!(await subj.count())) {
    await p.locator(`[data-fui-tree-item-value$="${GBC_GENERAL}"]`).first().click();   // 末尾一致(部分一致だとチーム行や別チャネルに当たる)
    await p.waitForTimeout(4000);
    await p.getByRole('button', { name: 'チャネルで投稿' }).first().click();
    await p.waitForTimeout(2500);
  }
  const head = await p.evaluate(() => document.querySelector('[data-tid="channel-header-title"],h1,h2')?.innerText || ''); // 参考値
  await subj.first().fill(cfg.subject);                                               // 件名は必須
  const ed = p.locator('div[role=textbox][contenteditable=true]').last(); await ed.click();
  await p.keyboard.type('@GBC', { delay: 80 }); await p.waitForTimeout(2500);
  await p.keyboard.press('Enter'); await p.waitForTimeout(800); await p.keyboard.type(' ');   // GBCチームをメンション(先頭候補)
  await typeLines(p, ['', ...cfg.lines, '']);
  await p.keyboard.type(cfg.url + ' ', { delay: 5 });                                  // 末尾の空白でURLがリンク化
  await p.waitForTimeout(1500);
  await p.locator('button[aria-label*="添付"]').last().click(); await p.waitForTimeout(1200);
  const [fc] = await Promise.all([p.waitForEvent('filechooser', { timeout: 15000 }), p.locator('[role=menuitem]:has-text("このデバイスからアップロード")').first().click()]);
  await fc.setFiles(cfg.image); await p.waitForTimeout(6000);
  return await p.evaluate(({ subjSel }) => {
    const s = document.querySelector(subjSel); const e = [...document.querySelectorAll('[contenteditable=true]')].pop();
    const t = e.innerText.replace(/⁠/g, '');
    return { subject: s && s.value, bodyHead: t.slice(0, 40), hasMentionGBC: /^GBC/.test(t), hasLink: !!e.querySelector('a[href*="4koma_"]') || t.includes('4koma_'), attachmentNodes: document.querySelectorAll('[data-tid*="attachment" i],[data-tid*="file" i]').length, channelHeader: document.title.slice(0, 40) };
  }, { subjSel: 'input[placeholder="件名を追加"],textarea[placeholder="件名を追加"]' });
}

async function viva(b) {
  const ctx = b.contexts()[0]; const p = ctx.pages().find(x => x.url().includes('engage.cloud')) || ctx.pages()[0];
  await p.setViewportSize({ width: 1500, height: 950 });
  if (!p.url().includes('/groups/')) {            // 「こちらGlobal Q編集部」コミュニティへ
    await p.goto('https://engage.cloud.microsoft/', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000);
    await p.locator('a:has-text("こちらGlobal Q編集部")').first().click(); await p.waitForTimeout(5000);
  }
  await p.getByText('Share thoughts, ideas, or updates').first().click(); await p.waitForTimeout(2500);
  // 名義確認(Global Q以外なら中止)
  const who = await p.evaluate(() => (document.querySelector('[role=dialog]') || document.body).innerText.slice(0, 120));
  if (!/Global Q/.test(who)) throw new Error('投稿者がGlobal Q名義ではありません: ' + who.slice(0, 60));
  const ed = p.locator('[contenteditable=true]').last(); await ed.click();
  await typeLines(p, [cfg.viva_title, '', ...cfg.lines, '']);
  await p.keyboard.type(cfg.url + ' ', { delay: 5 }); await p.waitForTimeout(2500);
  const [fc] = await Promise.all([p.waitForEvent('filechooser', { timeout: 15000 }), p.locator('[aria-label*="Add images"]').first().click()]);
  await fc.setFiles(cfg.image);
  await p.waitForFunction(() => { const b = [...document.querySelectorAll('button')].find(x => x.innerText.trim() === 'Post'); return b && !b.disabled; }, null, { timeout: 60000 }); // 画像アップロード完了=Postが有効化
  return await p.evaluate(() => { const d = document.querySelector('[role=dialog]') || document.body; return { author: d.innerText.slice(0, 40).replace(/\n/g, ' '), bodyHead: d.querySelector('[contenteditable=true]').innerText.slice(0, 40), imgs: d.querySelectorAll('img[src^="blob:"],img[src*="attachment"]').length, postEnabled: true }; });
}

(async () => {
  const out = {};
  if (which !== 'viva') out.teams = await teams(await chromium.connectOverCDP('http://127.0.0.1:9226'));
  if (which !== 'teams') out.viva = await viva(await chromium.connectOverCDP('http://127.0.0.1:9232'));
  console.log(JSON.stringify(out, null, 1)); // ここで止まる。投稿ボタンは人が押す
  process.exit(0);
})().catch(e => { console.error('ERR', e.message.slice(0, 300)); process.exit(1); });
