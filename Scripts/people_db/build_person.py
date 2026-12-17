#!/usr/bin/env python3
"""交友関係情報/<氏名>/ を作り、Outlookメール・予定からプロフィール素材を集める。
使い方: build_person.py "氏名" email [email...]   (既存の プロフィール.md は上書きせず 自動集計_YYYYMMDD.md を追加)"""
import json,sys,os,re,datetime,collections
HOME=os.path.expanduser('~')
BASE=f"{HOME}/dentsuDropbox Dropbox/中村正樹/交友関係情報"
name=sys.argv[1]; emails=[e.lower() for e in sys.argv[2:]]
d=f"{BASE}/{name}"
for sub in ['メール','録音・会話','写真','その他']: os.makedirs(f"{d}/{sub}",exist_ok=True)
mails=[]
for l in open(f"{HOME}/OutlookExport/parsed_emails.jsonl"):
    try:e=json.loads(l)
    except: continue
    hay=(e.get('from','')+e.get('to','')+e.get('cc','')).lower()
    if any(x in hay for x in emails): mails.append(e)
mails.sort(key=lambda e:e.get('date',''))
cal=json.load(open(f"{HOME}/CalendarExport/calendar_events.json"))['events']
mt=[]
for c in cal:
    hay=(c.get('organizer','')+str(c.get('requiredAttendees',''))+str(c.get('optionalAttendees',''))).lower()
    if any(x in hay for x in emails): mt.append(c)
mt.sort(key=lambda c:c['start'])
sig=''
for e in reversed(mails):
    if any(x in e.get('from','').lower() for x in emails):
        b=re.sub(r'<[^>]+>','',e.get('body','')); b=re.sub(r'\r','',b)
        tail=[s.strip() for s in b.strip().split('\n') if s.strip()][-12:]
        sig='\n'.join(tail)[:500]; break
subj=collections.Counter(re.sub(r'^(RE|FW|Fwd?):\s*','',e.get('subject',''),flags=re.I) for e in mails)
today=datetime.date.today().strftime('%Y%m%d')
out=[f"# {name} 自動集計 {today}",f"- メール: {', '.join(emails)}",f"- 件数: メール {len(mails)}件 / 予定 {len(mt)}件",
 f"- 初回メール: {mails[0]['date'][:10] if mails else '-'} / 直近: {mails[-1]['date'][:10] if mails else '-'}",
 "\n## 直近の件名(上位)"]+[f"- {s} ({n})" for s,n in subj.most_common(8)]
out+=["\n## 直近の予定"]+[f"- {c['start'][:10]} {c['subject']}" for c in mt[-8:]]
if sig: out+=["\n## 署名らしき文面(本人送信メール末尾)","```",sig,"```"]
open(f"{d}/自動集計_{today}.md",'w').write('\n'.join(out)+'\n')
prof=f"{d}/プロフィール.md"
if not os.path.exists(prof):
    open(prof,'w').write(f"---\nname: {name}\nemails: [{', '.join(emails)}]\n---\n# {name}\n\n## どんな人\n(要約。会話・メールから随時追記)\n\n## 接点ログ\n\n## 話題・好み・家族など(私的メモ)\n\n## 関連\n- [[自動集計_{today}]]\n")
print(name,len(mails),'mails',len(mt),'events')
