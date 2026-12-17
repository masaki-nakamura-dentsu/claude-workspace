import json; from urllib.parse import quote; from api import OL
log=json.load(open('drafts.json'))
with OL() as o:
    r=o.call('GET',"mailfolders/sentitems/messages?$top=60&$orderby=SentDateTime%20desc&$select=Subject,ToRecipients,SentDateTime")['value']
    sent={x['EmailAddress']['Address'].lower() for m in r if m['SentDateTime']>='2026-11-26' and '生成AI活用状況' in m['Subject'] and len(m['ToRecipients'])==1 for x in m['ToRecipients']}
    dr=o.call('GET',"mailfolders/drafts/messages?$top=100&$select=Subject,ToRecipients")['value']
    drafts={x['EmailAddress']['Address'].lower() for m in dr if '生成AI活用状況' in m['Subject'] for x in m['ToRecipients']}
    print('sent',[k for k,v in log.items() if v['to'].lower() in sent])
    print('draft',[k for k,v in log.items() if v['to'].lower() in drafts])
