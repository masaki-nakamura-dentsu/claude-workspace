// 選別済み記事の英語版(/en/)または中国語版(/cn/)本文を同じ記事IDで取得し、JSONで標準出力する。
// 使い方: node fetch_lang.js en:355612 cn:355500 ...   出力: {"en:355612":{title,body}|null,...}
const open = require('./cdp.js');
const js = () => {
  const mc = document.querySelector('.main-contents'); if (!mc) return null;
  const h1 = (document.querySelector('h1') || {}).innerText || '';
  const lines = mc.innerText.split('\n').map(s => s.trim());
  let end = lines.findIndex(l => /^(Related News|相关新闻|相关资讯|Latest Featured News|最新.*(关注|热点))/.test(l)); if (end < 0) end = lines.length;
  return { h1, lines: lines.slice(0, end) };
};
(async () => {
  const p = await open(+(process.env.MLN_PORT || 9229)); const out = {};
  try {
    for (const k of process.argv.slice(2)) {
      const [lang, id] = k.split(':'); out[k] = null;
      await p.goto(`https://www.marklines.com/${lang}/news/${id}`);
      if (!await p.waitFor(`!!document.querySelector('.main-contents')`, 15000)) continue;
      out[k] = await p.eval(`(${js})()`); await p.sleep(600);
    }
  } finally { await p.close(); }
  console.log(JSON.stringify(out)); process.exit(0);
})().catch(e => { console.error('ERROR', e.message); process.exit(1); });
