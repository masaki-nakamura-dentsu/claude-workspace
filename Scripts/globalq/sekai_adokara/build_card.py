# Global_info_tools の「一般」セクションに「世界のアドから」カード(4枚目)を新しい行として追加
import re,html,json,uuid,sys
t=open('Global_info_tools_canvas_backup_20261214.html').read()
parts=re.split(r'(?=<div data-sp-canvascontrol=)',t)
def enc(s): return html.escape(s,quote=True).replace('{','&#123;').replace('}','&#125;').replace(':','&#58;')
def getcd(p): return json.loads(html.unescape(re.search(r'data-sp-controldata="([^"]*)"',p).group(1)))
def setcd(p,cd): return re.sub(r'data-sp-controldata="[^"]*"','data-sp-controldata="'+enc(json.dumps(cd,ensure_ascii=False,separators=(',',':')))+'"',p,count=1)
def getwp(p): return json.loads(html.unescape(re.search(r'data-sp-webpartdata="([^"]*)"',p).group(1)))
def setwp(p,w): return re.sub(r'data-sp-webpartdata="[^"]*"','data-sp-webpartdata="'+enc(json.dumps(w,ensure_ascii=False,separators=(',',':')))+'"',p,count=1)
g=lambda:str(uuid.uuid4())
# 一般ゾーン(zone10)の直後に新ゾーンを入れる。zone>=11 は +1
out=[]; idx10_end=None
for i,p in enumerate(parts):
    cd=None
    if 'data-sp-controldata' in p:
        try: cd=getcd(p)
        except: pass
    if cd and 'position' in cd and cd['position'].get('zoneIndex',0)>=11:
        cd['position']['zoneIndex']+=1; p=setcd(p,cd)
    out.append(p)
    if cd and cd.get('position',{}).get('zoneIndex')==10: idx10_end=len(out)
NZ=11; ZID=g(); PAGE='/sites/globalonedentsu/SitePages/info_tool_sekai_adokara.aspx'
IMG='/sites/globalonedentsu/SiteAssets/SitePages/Global_info_tools/2668960597-世界のアドから-KV.png'
def place(p,sec,ctl,fac=4):
    cd=getcd(p); cd['position'].update(zoneIndex=NZ,zoneId=ZID,sectionIndex=sec,sectionFactor=fac,controlIndex=ctl); cd['id']=g(); return cd
# 画像: Stylusカード(parts[22])を雛形
p=parts[22]; cd=place(p,1,1); iid=cd['id']; p=setcd(p,cd)
w=getwp(p); w['instanceId']=iid
w['serverProcessedContent']['imageSources']={'imageSource':IMG}
w['serverProcessedContent']['links']={'linkUrl':'https://esq365.sharepoint.com'+PAGE}
w['serverProcessedContent']['customMetadata']={'imageSource':{'siteId':'a1f2192f-cc65-40e4-bc07-b340c68f7516','webId':'afca1568-87f3-484d-bca9-9403c459f4e6','listId':'2000be69-d0dc-4377-b66a-996ba5a151dc','uniqueId':'6eb9c867-dc13-4fad-b8f1-1d64df93db7d','width':1280,'height':720}}
w['properties'].update(fileName='2668960597-世界のアドから-KV.png',uniqueId='6eb9c867-dc13-4fad-b8f1-1d64df93db7d',imgWidth=1280,imgHeight=720,altText='世界のアドから')
p=setwp(p,w)
p=re.sub(r'<div data-sp-htmlproperties="">.*</div></div></div>$','<div data-sp-htmlproperties=""><img data-sp-prop-name="imageSource" src="'+IMG+'" data-sp-cust-siteId="a1f2192f-cc65-40e4-bc07-b340c68f7516" data-sp-cust-webId="afca1568-87f3-484d-bca9-9403c459f4e6" data-sp-cust-listId="2000be69-d0dc-4377-b66a-996ba5a151dc" data-sp-cust-uniqueId="6eb9c867-dc13-4fad-b8f1-1d64df93db7d" data-sp-cust-width="1280" data-sp-cust-height="720" /><a data-sp-prop-name="linkUrl" href="'+PAGE+'"></a></div></div></div>',p,flags=re.S)
img=p
# 見出し(ZUNOのh4 = parts[17])
p=parts[17]; p=setcd(p,place(p,1,2))
p=re.sub(r'<h4 style="[^"]*">.*</h4>','<h4 style="text-align&#58;center;">世界のアドから ～３分で分かる、今日の国際トピックス～</h4>',p); h4=p
# 説明(ZUNO parts[18])
p=parts[18]; p=setcd(p,place(p,1,3))
body=('<div data-sp-rte=""><p><span class="fontSizeMedium">生成AIを活用し、Campaign／Adweek／Ad Ageなど海外専門メディアの広告・マーケティング業界ニュースを、ほぼ毎営業日お届けします。業界再編、大型アカウントの動き、規制、広告費動向など、今日おさえたい国際トピックスを3分で把握できます。</span><br>'
 '<a href="'+PAGE+'"><span class="fontSizeMedium">詳細はこちら</span></a><br> </p></div>')
p=re.sub(r'<div data-sp-rte="">.*</div></div>$',body+'</div>',p,flags=re.S); desc=p
# 空セクション2つ
empties=[]
for sec in (2,3):
    e=parts[43]; cd=getcd(e); cd['position'].update(zoneIndex=NZ,zoneId=ZID,sectionIndex=sec,sectionFactor=4,controlIndex=1); empties.append(setcd(e,cd))
out[idx10_end:idx10_end]=[img,h4,desc]+empties
open(sys.argv[1],'w').write(''.join(out)); print(len(''.join(out)),idx10_end)
