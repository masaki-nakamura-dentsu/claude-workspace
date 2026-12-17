# info_tool_sanitary の骨格から info_tool_sekai_adokara.aspx のCanvasContent1を作る
import re,html,json,uuid,sys
SRC='canvas_info_tool_sanitary.html'
OUT=sys.argv[1] if len(sys.argv)>1 else 'canvas_info_tool_sekai_adokara.html'
t=open(SRC).read()
parts=re.split(r'(?=<div data-sp-canvascontrol=)',t)
def enc(s):
    return html.escape(s,quote=True).replace('{','&#123;').replace('}','&#125;').replace(':','&#58;')
def getcd(p):
    return json.loads(html.unescape(re.search(r'data-sp-controldata="([^"]*)"',p).group(1)))
def setcd(p,cd):
    return re.sub(r'data-sp-controldata="[^"]*"','data-sp-controldata="'+enc(json.dumps(cd,ensure_ascii=False,separators=(',',':')))+'"',p,count=1)
def getwp(p):
    return json.loads(html.unescape(re.search(r'data-sp-webpartdata="([^"]*)"',p).group(1)))
def setwp(p,w):
    return re.sub(r'data-sp-webpartdata="[^"]*"','data-sp-webpartdata="'+enc(json.dumps(w,ensure_ascii=False,separators=(',',':')))+'"',p,count=1)
def retarget(p,zone,zid,sec=1,fac=12,ctl=1):
    cd=getcd(p); cd['position'].update(zoneIndex=zone,zoneId=zid,sectionIndex=sec,sectionFactor=fac,controlIndex=ctl); return setcd(p,cd)
g=lambda:str(uuid.uuid4())
PAGE='https://esq365.sharepoint.com/sites/globalonedentsu/SitePages/info_tool_sekai_adokara.aspx'
IMG='/sites/globalonedentsu/SiteAssets/SitePages/Global_info_tools/2668960597-世界のアドから-KV.png'
TITLE='世界のアドから ～３分で分かる、今日の国際トピックス～'
# hero
p=parts[2]; w=getwp(p); w['properties']['title']=TITLE; parts[2]=setwp(p,w)
# 説明
p=parts[3]
body=('<div data-sp-rte=""><p>生成AIを活用して、海外の広告・マーケティング業界ニュースを、ほぼ毎営業日お届けします。</p>'
 '<p>Campaign／Adweek／Ad Ageなどの海外専門メディアを中心に、業界再編、大型アカウントの動き、規制、広告費動向など、今日おさえたい国際トピックスを3分で把握できます。</p>'
 '<p>発行：マーケティング統括センター メディアイノベーション研究部</p></div>')
parts[3]=re.sub(r'<div data-sp-rte="">.*</div></div>$',body+'</div>',p,flags=re.S)
# 画像(KV)
p=parts[5]; w=getwp(p)
w['serverProcessedContent']['imageSources']={'imageSource':IMG}
w['serverProcessedContent']['customMetadata']={'imageSource':{'siteId':'a1f2192f-cc65-40e4-bc07-b340c68f7516','webId':'afca1568-87f3-484d-bca9-9403c459f4e6','listId':'2000be69-d0dc-4377-b66a-996ba5a151dc','uniqueId':'6eb9c867-dc13-4fad-b8f1-1d64df93db7d','width':1280,'height':720}}
pr=w['properties']; pr.update(fileName='2668960597-世界のアドから-KV.png',uniqueId='{6eb9c867-dc13-4fad-b8f1-1d64df93db7d}',imgWidth=1280,imgHeight=720,siteId='a1f2192f-cc65-40e4-bc07-b340c68f7516',webId='afca1568-87f3-484d-bca9-9403c459f4e6',listId='{2000BE69-D0DC-4377-B66A-996BA5A151DC}',altText='世界のアドから')
p=setwp(p,w)
p=re.sub(r'<div data-sp-htmlproperties="">.*</div></div></div>$','<div data-sp-htmlproperties=""><img data-sp-prop-name="imageSource" src="'+IMG+'" data-sp-cust-siteId="a1f2192f-cc65-40e4-bc07-b340c68f7516" data-sp-cust-webId="afca1568-87f3-484d-bca9-9403c459f4e6" data-sp-cust-listId="2000be69-d0dc-4377-b66a-996ba5a151dc" data-sp-cust-uniqueId="6eb9c867-dc13-4fad-b8f1-1d64df93db7d" data-sp-cust-width="1280" data-sp-cust-height="720" /></div></div></div>',p,flags=re.S)
parts[5]=p
# リスト2ゾーン
H_TMPL=parts[6]; L_TMPL=parts[7]
def heading(text,zone,zid):
    p=retarget(H_TMPL,zone,zid,1,12,1); cd=getcd(p); cd['id']=g(); p=setcd(p,cd)
    return re.sub(r'<div data-sp-rte="">.*</div></div>$','<div data-sp-rte=""><blockquote><p><span class="fontColorPurple">'+text+'</span></p></blockquote></div></div>',p,flags=re.S)
def listwp(zone,zid,view):
    p=retarget(L_TMPL,zone,zid,1,12,2); cd=getcd(p); iid=g(); cd['id']=iid; cd['reservedWidth']=1188; cd['reservedHeight']=400; p=setcd(p,cd)
    w=getwp(p); w['instanceId']=iid
    w['title']='リスト'; w['description']='このサイトからリストを表示します。'
    w['serverProcessedContent']['searchablePlainTexts']={'listTitle':'世界のアドから'}
    w['properties']={'isDocumentLibrary':False,'selectedListId':'00339ebd-90b7-41e7-b51b-9a18c103f42d','selectedListUrl':'/sites/globalonedentsu/Lists/List1','webRelativeListUrl':'/Lists/List1','selectedViewId':view,'hideCommandBar':True,'webpartHeightKey':1,'selectedListTemplateTypeId':''}
    p=setwp(p,w)
    return p.replace('資料：サニタリーレポート','世界のアドから')
z4,z5,z6,z7=g(),g(),g(),g()
new=[heading('最新の配信',4,z4),listwp(4,z4,'6fdeab67-4f99-43d1-bf82-38a5aaac9a2b'),
     heading('過去の配信一覧',5,z5),listwp(5,z5,'f50c783b-aa9a-4ae5-bd93-e86b85240b3e')]
out=parts[:6]+new+[retarget(parts[35],6,z6),retarget(parts[36],7,z7),parts[37]]
open(OUT,'w').write(''.join(out))
print(len(''.join(out)))
# カード(Global_info_tools用)
if len(sys.argv)>2:
    pass
