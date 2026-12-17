// docxを自動車担当者ポータルの ニュースレターアーカイブ/自動車ニュース/ にアップロード(aicon)。同名があれば上書きしない(失敗扱い)。
// 使い方: node upload.js <docx>
const open = require('./cdp.js'); const fs = require('fs'), path = require('path');
const file = process.argv[2]; if (!file) { console.error('usage: upload.js file'); process.exit(2); }
const SITE = '/sites/msteams_8ec5ea', FOLDER = SITE + '/Shared Documents/ニュースレターアーカイブ/自動車ニュース';
(async () => {
  const b64 = fs.readFileSync(file).toString('base64'), name = path.basename(file);
  const p = await open(+(process.env.MLN_PORT || 9229));
  try {
    await p.goto('https://esq365.sharepoint.com' + SITE + '/Shared%20Documents/Forms/AllItems.aspx'); await p.sleep(2500);
    const u = await p.eval('location.href'); if (/login|signin/i.test(u)) throw new Error('LOGIN_REQUIRED');
    const fn = async ([site, folder, name, b64]) => {
      const h = { Accept: 'application/json;odata=nometadata' };
      const dig = (await (await fetch(site + '/_api/contextinfo', { method: 'POST', headers: h })).json()).FormDigestValue;
      const q = s => encodeURIComponent(s).replace(/'/g, "''");
      const ex = await fetch(`${site}/_api/web/GetFileByServerRelativeUrl('${q(folder + '/' + name)}')`, { headers: h });
      if (ex.status === 200) return { status: 'EXISTS' };
      const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
      const x = await fetch(`${site}/_api/web/GetFolderByServerRelativeUrl('${q(folder)}')/Files/add(url='${encodeURIComponent(name)}',overwrite=false)`, { method: 'POST', headers: { ...h, 'X-RequestDigest': dig }, body: bin });
      return { status: x.status, t: (await x.text()).slice(0, 200) };
    };
    const r = await p.eval(`(${fn})(${JSON.stringify([SITE, FOLDER, name, b64])})`);
    console.log(JSON.stringify(r)); if (r.status !== 200) throw new Error('upload ' + JSON.stringify(r));
  } finally { await p.close(); }
  process.exit(0);
})().catch(e => { console.error('ERROR', e.message); process.exit(1); });
