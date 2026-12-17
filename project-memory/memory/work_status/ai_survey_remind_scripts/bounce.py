from api import OL
with OL() as o:
    for m in o.call('GET',"mailfolders/inbox/messages?$top=60&$orderby=ReceivedDateTime%20desc&$select=Subject,From,ReceivedDateTime,BodyPreview")['value']:
        s=m['Subject'] or ''
        if m['ReceivedDateTime']>='2026-11-26T04' and any(k in s for k in ['生成AI','Undeliver','配信不能','配信できません','Automatic','自動']):
            print(m['ReceivedDateTime'][11:16],m.get('From',{}).get('EmailAddress',{}).get('Address'),'|',s[:60],'|',m['BodyPreview'][:150].replace('\n',' '))
