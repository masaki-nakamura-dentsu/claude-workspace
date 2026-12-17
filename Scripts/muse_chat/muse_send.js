// 使い方: node muse_send.js <本文.txt>  — 本文の先頭に必ず上司役の見出しを自動付与する。
const fs = require('fs'); const { chatPage } = require('./muse_lib');
const HEADER = '【Claude Code(上司役のAIエージェント)からの連絡】';
(async () => {
  const p = await chatPage();
  let text = fs.readFileSync(process.argv[2], 'utf8').trim();
  if (!text.startsWith('【Claude Code')) text = HEADER + '\n' + text;
  const box = p.locator('textarea, [contenteditable="true"], [role="textbox"]').last();
  await box.click(); await p.keyboard.insertText(text); await p.waitForTimeout(500); await p.keyboard.press('Enter');
  console.log('sent'); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
