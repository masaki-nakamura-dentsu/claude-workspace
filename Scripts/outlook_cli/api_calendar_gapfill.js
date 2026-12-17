#!/usr/bin/env node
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

const addrs = (type, atts) => {
  const s = (atts || []).filter((a) => a.Type === type).map((a) => a.EmailAddress.Address).join(';');
  return s ? s + ';' : '';
};
const noTz = (s) => (s || '').replace(/Z$/, '').replace(/\.\d+$/, '') ; // 例 2017-07-02T16:00:00
const toRow = (e) => ({
  subject: e.Subject || '',
  start: noTz(e.Start.DateTime) + '.0000000', end: noTz(e.End.DateTime) + '.0000000',
  startWithTimeZone: noTz(e.Start.DateTime) + '+00:00', endWithTimeZone: noTz(e.End.DateTime) + '+00:00',
  isHtml: String((e.Body && e.Body.ContentType) === 'HTML' ? 'True' : 'False'),
  responseType: ((e.ResponseStatus && e.ResponseStatus.Response) || 'none').replace(/^./, (c) => c.toLowerCase()),
  responseTime: (e.ResponseStatus && e.ResponseStatus.Time) || '0001-01-01T00:00:00+00:00',
  id: e.Id, createdDateTime: e.DateTimeCreated || '', lastModifiedDateTime: e.LastModifiedDateTime || e.DateTimeLastModified || '',
  organizer: (e.Organizer && e.Organizer.EmailAddress && e.Organizer.EmailAddress.Address) || '',
  timeZone: 'UTC', seriesMasterId: e.SeriesMasterId || '', iCalUId: e.iCalUId || '',
  categories: JSON.stringify(e.Categories || []), webLink: e.WebLink || '',
  requiredAttendees: addrs('Required', e.Attendees), optionalAttendees: addrs('Optional', e.Attendees),
  resourceAttendees: addrs('Resource', e.Attendees),
  location: (e.Location && e.Location.DisplayName) || '', importance: (e.Importance || 'normal').toLowerCase(),
  isAllDay: e.IsAllDay ? 'True' : 'False', recurrence: 'none',
  reminderMinutesBeforeStart: String(e.ReminderMinutesBeforeStart ?? ''), isReminderOn: e.IsReminderOn ? 'True' : 'False',
  showAs: (e.ShowAs || '').toLowerCase(), responseRequested: e.ResponseRequested ? 'True' : 'False',
  sensitivity: (e.Sensitivity || 'normal').toLowerCase(), body: (e.Body && e.Body.Content) || '',
});

(async () => {
  const doc = JSON.parse(fs.readFileSync(OUT, 'utf8'));
  const byId = new Map(doc.events.map((r) => [r.id, r]));
  const auth = await captureToken();
  if (!auth) { console.error('トークンを取得できません(Outlookにログインしているか確認)'); process.exit(2); }
  const H = { Authorization: auth, Accept: 'application/json', Prefer: 'outlook.timezone="UTC"' };
  const s = new Date(Date.now() - PAST * 86400000).toISOString(), e = new Date(Date.now() + FUTURE * 86400000).toISOString();
  let url = `${BASE}/api/v2.0/me/calendarview?startDateTime=${s}&endDateTime=${e}&$top=250&$orderby=Start/DateTime`;
  let seen = 0, matched = 0, added = 0, updated = 0;
  while (url) {
    const r = await fetch(url, { headers: H });
    if (!r.ok) { console.error('HTTP', r.status); process.exit(3); }
    const j = await r.json();
    for (const ev of j.value || []) {
      seen++;
      const row = toRow(ev), old = byId.get(row.id);
      if (!old) { byId.set(row.id, row); added++; }
      else { matched++; if (Date.parse(row.lastModifiedDateTime) - Date.parse(old.lastModifiedDateTime || 0) > 1000) { byId.set(row.id, row); updated++; } }
    }
    url = j['@odata.nextLink'] || null;
  }
  console.log(`API ${seen} 件 / 既存一致 ${matched} / 追加 ${added} / 更新 ${updated}${dryRun ? ' (dry-run)' : ''}`);
  if (!dryRun && (added || updated)) {
    const merged = [...byId.values()].sort((a, b) => (a.start || '').localeCompare(b.start || ''));
    const tmp = OUT + '.tmp';
    fs.writeFileSync(tmp, JSON.stringify({ ...doc, event_count: merged.length, events: merged }, null, 2));
    fs.renameSync(tmp, OUT);
  }
  process.exit(0);
})();
