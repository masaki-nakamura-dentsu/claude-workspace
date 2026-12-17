#!/usr/bin/env node
// ChatGPT(音声モード)の翻訳文 → Teamsチャットへ自動投稿するブリッジ
// 使い方: node bridge.js --chat "会議名" [--post] [--self] [--port 9226] [--prefix "🌐 "]
//   既定は dry-run(投稿せず標準出力に出すだけ)。--post で実投稿。
const { chromium } = require(process.env.PW_PATH || (require('os').homedir() + '/.local/share/claude-playwright/node_modules/playwright'));
const { newTab } = require(require("path").join(__dirname, "..", "browser_common", "newtab"));
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i < 0 ? d : (process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[i + 1] : true); };
const PORT = arg('port', 9226), POST = !!arg('post', false), SELF = !!arg('self', false);
const CHAT = arg('chat', ''), PREFIX = arg('prefix', '🌐 '), SETTLE_MS = +arg('settle', 2500), POLL_MS = 700;
const ROLE = arg('role', 'assistant');     // 読み取る側(音声モードの翻訳=assistant)
const log = (...a) => console.error(new Date().toTimeString().slice(0, 8), ...a);

async function openTeamsChat(page) {
  const leaves = await page.evaluate(() => [...document.querySelectorAll('[data-tid="simple-collab-dnd-rail"] [role="treeitem"]')]
    .filter(e => !e.querySelector('[role="treeitem"]')).map(e => e.innerText.replace(/\s+/g, ' ').trim()));
  let want;
  if (SELF) want = leaves.filter(t => t.includes('(あなた)'));
  else want = leaves.filter(t => t === CHAT); if (!want.length && !SELF) want = leaves.filter(t => t.includes(CHAT));
  if (want.length !== 1) throw new Error(`宛先が一意に決まりません(${want.length}件): ${JSON.stringify(want.slice(0, 5))}`);
  await page.locator('[data-tid="simple-collab-dnd-rail"] [role="treeitem"]').filter({ hasText: want[0].slice(0, 30) }).last().click();
  await page.waitForTimeout(1500);
  return want[0];
}
async function sendTeams(page, text) {
  await page.locator('[data-tid="ckeditor"]').first().waitFor({ state: 'visible', timeout: 15000 }).catch(() => {});
  const boxes = page.locator('[data-tid="ckeditor"]'); let box = null;
  for (let i = 0; i < await boxes.count(); i++) if (await boxes.nth(i).isVisible()) { box = boxes.nth(i); break; }
  if (!box) throw new Error('投稿欄が見つかりません');
  await box.click();
  const lines = text.split('\n');
  for (let i = 0; i < lines.length; i++) { await page.keyboard.insertText(lines[i]); if (i < lines.length - 1) await page.keyboard.press('Shift+Enter'); }
  await page.locator('button[data-tid="sendMessageCommands-send"]').click();
  await page.waitForTimeout(600);
}
(async () => {
  if (POST && !SELF && !CHAT) { console.error('--chat "会議名" か --self を指定してください'); process.exit(1); }
  const b = await chromium.connectOverCDP('http://127.0.0.1:' + PORT);
  const ctx = b.contexts()[0];
  if (arg('test-post', '')) {   // 投稿経路だけの確認: テキストを1件投稿して終了
    const t = await newTab(ctx); await t.goto('https://teams.cloud.microsoft/v2/', { waitUntil: 'domcontentloaded' });
    await t.waitForSelector('[data-tid="simple-collab-dnd-rail"]', { timeout: 60000 });
    log('投稿先:', await openTeamsChat(t)); await sendTeams(t, PREFIX + arg('test-post')); log('送信済み'); await t.close(); process.exit(0);
  }
  const INSTR = 'これから会議の同時通訳をお願いします。聞こえた日本語は英語に、英語は日本語に、訳文だけを話して・書いてください。質問・感想・相づち・要約は一切せず、聞き取れないときは何も言わないでください。';
  // 専用タブを新規に開く(既存のChatGPTタブには触れない)。--cgurl 指定時はそのURLを含む既存タブを監視
  let cg, own = false;
  if (arg('cgurl', '')) cg = ctx.pages().find(p => p.url().includes(arg('cgurl')));
  else {
    own = true; cg = await newTab(ctx);
    await ctx.grantPermissions(['microphone'], { origin: 'https://chatgpt.com' }).catch(() => {});
    if (arg('show', false)) {   // 画面に出す(確認用)。既定は画面外のまま
      const cdp = await ctx.newCDPSession(cg); const { windowId } = await cdp.send('Browser.getWindowForTarget');
      await cdp.send('Browser.setWindowBounds', { windowId, bounds: { windowState: 'normal', left: 100, top: 80, width: 1200, height: 860 } });
      await cg.bringToFront();
    }
    await cg.goto('https://chatgpt.com/', { waitUntil: 'domcontentloaded' }); await cg.waitForTimeout(4000);
    if (arg('start-voice', false)) {
      const chatBtn = cg.getByRole('button', { name: 'Chat', exact: true }); if (await chatBtn.count()) { await chatBtn.first().click().catch(() => {}); await cg.waitForTimeout(1500); }
      const comp = cg.locator('.ProseMirror[contenteditable="true"], #prompt-textarea').first(); await comp.click(); await cg.keyboard.insertText(INSTR); await cg.waitForTimeout(500); await cg.keyboard.press('Enter');
      await cg.waitForTimeout(9000);
      await cg.locator('button[aria-label="音声会話を開始"]').first().click(); log('音声モード開始');
      await cg.waitForTimeout(4000);
    }
  }
  if (!cg) throw new Error('ChatGPTのタブが見つかりません');
  let teams = null;
  if (POST) {
    teams = await newTab(ctx);
    await teams.goto('https://teams.cloud.microsoft/v2/', { waitUntil: 'domcontentloaded' });
    await teams.waitForSelector('[data-tid="simple-collab-dnd-rail"]', { timeout: 60000 });
    const name = await openTeamsChat(teams); log('投稿先:', name);
  } else log('DRY-RUN(投稿しません)。--post で実投稿');
  const sent = new Map(); let last = '', lastChange = Date.now(), n = 0;
  log('監視開始 ChatGPT:', cg.url());
  { const base = await cg.evaluate(r => [...document.querySelectorAll(`[data-content-search-unit-key$=":${r}"], [data-message-author-role="${r}"]`)].map((e, i) => [e.getAttribute('data-content-search-unit-key') || ('i' + i), e.innerText.replace(/^\s*(ChatGPT|あなた)\s*の発言:\s*/, '').trim()]), ROLE); base.forEach(([k, m]) => sent.set(k, m)); log('既存メッセージ', base.length, '件は無視'); }
  for (;;) {
    const msgs = await cg.evaluate(r => [...document.querySelectorAll(`[data-content-search-unit-key$=":${r}"], [data-message-author-role="${r}"]`)].map((e, i) => [e.getAttribute('data-content-search-unit-key') || ('i' + i), e.innerText.replace(/^\s*(ChatGPT|あなた)\s*の発言:\s*/, '').trim()]), ROLE).catch(() => []);
    const snap = JSON.stringify(msgs);
    if (snap !== last) { last = snap; lastChange = Date.now(); }
    if (Date.now() - lastChange >= SETTLE_MS) {
      const parts = [];
      for (const [k, m] of msgs) {
        const prev = sent.get(k) || '';
        if (m && m !== prev) {
          const delta = m.startsWith(prev) ? m.slice(prev.length).trim() : m;
          sent.set(k, m);
          if (delta) parts.push(delta);
        }
      }
      if (parts.length) {   // 同じ区切りで出た断片は1投稿にまとめる
        const text = parts.join(' ').replace(/\s+/g, ' ').trim(); n++; log(`#${n}`, text);
        if (POST) { try { await sendTeams(teams, PREFIX + text); } catch (e) { log('投稿失敗:', e.message); } }
      }
    }
    await new Promise(r => setTimeout(r, POLL_MS));
  }
})().catch(e => { console.error('ERROR', e.message); process.exit(1); });
