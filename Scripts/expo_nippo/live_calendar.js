// 使い方: node live_calendar.js 開始日 終了日(含まない) 例: 2026-12-08 2026-12-09
// Outlook Web内部APIで『今ある』予定を直接取得(日本時間)。~/CalendarExport/calendar_events.json は削除された予定が残るので出席判定には使わない。
// 出力: 開始 終了 ShowAs 取消 応答 件名。ShowAs=Free(空き時間)・Declined・予定なしは不参加扱い。

// Outlook Web 内部API(/api/v2.0/me/calendarview)で ~/CalendarExport/calendar_events.json の取りこぼしを補う。
// Power Automate→OneDrive→sync_calendar_export.py 経路は残し、これは補助(通知前の自己修復用)。
// 追加するのは「未登録のid」と「API側が新しいlastModified」のイベントだけ。既存行の形式(CSV列)に合わせる。
// 使い方: node api_calendar_gapfill.js [--past 30] [--future 365] [--dry-run]
const fs = require('fs');
const HOME = process.env.HOME;
const IS_D14461 = fs.existsSync(`${HOME}/SalesforceExport/browser_profile`);
const PORT = IS_D14461 ? 9226 : 9231; // 会社アカウントのブラウザ(memory browser_account_routing)
const OUT = `${HOME}/CalendarExport/calendar_events.json`;
const BASE = 'https://outlook.cloud.microsoft';
const args = process.argv.slice(2);
const opt = (n, d) => (args.includes(n) ? Number(args[args.indexOf(n) + 1]) : d);
const dryRun = args.includes('--dry-run');
const PAST = opt('--past', 30), FUTURE = opt('--future', 365);

async function captureToken() {
  const t = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl);
  let auth = null, id = 0;
  const send = (m, p = {}) => ws.send(JSON.stringify({ id: ++id, method: m, params: p }));
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.method === 'Network.requestWillBeSentExtraInfo' && !auth) {
      const a = m.params.headers.authorization || m.params.headers.Authorization;
      if (a && a.startsWith('Bearer ')) auth = a;
    }
  };
  await new Promise((r) => (ws.onopen = r));
  send('Network.enable'); send('Page.enable'); send('Page.navigate', { url: `${BASE}/mail/` });
  for (let i = 0; i < 60 && !auth; i++) await new Promise((r) => setTimeout(r, 500));
  ws.close();
  await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`).catch(() => {});
  return auth;
}


(async()=>{
 const auth=await captureToken(); if(!auth){console.log('no token');process.exit(2);}
 const H={Authorization:auth,Accept:'application/json',Prefer:'outlook.timezone="Tokyo Standard Time"'};
 const [D0,D1]=process.argv.slice(2,4); const url=`${BASE}/api/v2.0/me/calendarview?startDateTime=${D0}T00:00:00&endDateTime=${D1}T00:00:00&$top=250&$orderby=Start/DateTime`;
 const r=await fetch(url,{headers:H}); console.log(r.status); const j=await r.json();
 for(const e of j.value||[]) console.log(e.Start.DateTime.slice(0,16),e.End.DateTime.slice(11,16),e.ShowAs,e.IsCancelled,(e.ResponseStatus||{}).Response,e.Subject);
})();
