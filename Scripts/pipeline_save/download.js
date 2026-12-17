// usage: node download.js <sharepoint-url> <outdir>  → prints saved file name
const { chromium } = require('playwright');
const { newTab } = require(require("path").join(__dirname, "..", "browser_common", "newtab"));
(async () => {
  const [url, outdir] = process.argv.slice(2);
  const b = await chromium.connectOverCDP('http://127.0.0.1:9226'); // 会社Mac d.co.jp bot
  const page = await newTab(b.contexts()[0]);
  let code = 0;
  try {
    const u = url + (url.includes('?') ? '&' : '?') + 'download=1';
    const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 60000 }), page.goto(u).catch(() => {})]);
    const name = dl.suggestedFilename();
    await dl.saveAs(outdir + '/' + name);
    console.log(name);
  } catch (e) { console.error('ERR ' + e.message); code = 1; }
  await page.close().catch(() => {});
  process.exit(code);
})();
