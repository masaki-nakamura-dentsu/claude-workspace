// dentsu.com側Teams(9233)のチャット一覧と未読を表示。使い終わったタブは閉じる。
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.connectOverCDP('http://127.0.0.1:9233');
  const ctx = b.contexts()[0];
  let page = ctx.pages().find(p => /teams\.(microsoft|cloud\.microsoft)/.test(p.url()));
  let opened = false;
  if (!page) { page = await ctx.newPage(); opened = true; await page.goto('https://teams.cloud.microsoft/', { waitUntil: 'domcontentloaded' }); }
  await page.waitForSelector('[data-tid="simple-collab-dnd-rail"]', { timeout: 60000 }).catch(() => {});
  await page.waitForTimeout(3000);
  console.log('URL:', page.url());
  const items = await page.$$eval('[data-tid="simple-collab-dnd-rail"] [role="treeitem"]', els =>
    els.filter(e => !e.querySelector('[role="treeitem"]')).map(e => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
  console.log(items.length + ' items'); items.slice(0, 40).forEach(t => console.log('-', t.slice(0, 100)));
  if (opened) await page.close();
  await b.close().catch(() => {});
})();
