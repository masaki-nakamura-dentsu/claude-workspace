// muse.ai(ペト)のチャットを個人Gmail用ブラウザ(maxakisan-bot, CDP 9230)経由で操作する共通部品。
// 会社Macの個人Gmail用ブラウザは9230(memory browser_account_routing)。個人Macは9227を使う場合は MUSE_PORT で指定。
const { chromium } = require(process.env.PLAYWRIGHT_PATH || '/Users/d14461/.local/share/claude-playwright/node_modules/playwright');
const PORT = process.env.MUSE_PORT || (require('os').homedir().includes('d14461') ? 9230 : 9227); // 個人Macはgmail用の共有ブラウザ9227に統一(2026-12-06)
async function chatPage() {
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${PORT}`);
  const pages = b.contexts()[0].pages();
  for (const p of pages) { if (p.url().startsWith('https://muse.ai') && /^(\(\d+\) )?(Chat|Muse|チャット)/.test(await p.title())) return p; }
  throw new Error('muse.aiのChatタブが見つかりません(ログイン切れの可能性)');
}
// 右サイドバー(「ペト / リンク済み」以降)を除いた会話部分のテキスト
async function chatText(p) {
  const t = await p.innerText('body');
  const i = t.search(/\nペト\n(リンク済み|確認中|.*\n)?\d* ?scheduled tasks|\nペト\n.{0,10}\n\d+ scheduled tasks/);
  return i > 0 ? t.slice(0, i) : t;
}
module.exports = { chatPage, chatText };
