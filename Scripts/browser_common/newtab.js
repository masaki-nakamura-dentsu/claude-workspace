// 新規タブを「新しいウィンドウ」ではなく既存ウィンドウ内に開く共通関数。
// context.newPage() は CDP接続だと別ウィンドウを作るため、これを使う。(ルール: memory feedback_one_window_per_account)
// 注意: 複数ウィンドウがある場合は最後にアクティブだったウィンドウに入る。ウィンドウは常に1つに保つこと。
async function newTab(ctx) {
  const browser = ctx.browser();
  if (!browser || ctx.pages().length === 0) return ctx.newPage(); // 既存ウィンドウが無いときだけ従来方式
  const bs = await browser.newBrowserCDPSession();
  try {
    const [pg] = await Promise.all([
      ctx.waitForEvent('page'),
      bs.send('Target.createTarget', { url: 'about:blank', newWindow: false }),
    ]);
    return pg;
  } finally { await bs.detach().catch(() => {}); }
}
module.exports = { newTab };
