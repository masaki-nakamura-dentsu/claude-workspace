import os,re,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.oxml.ns import qn
W='/Users/d14461/dentsuDropbox Dropbox/中村正樹/Work'
OUT=W+'/GBC_戦略企画部/GBCインテリジェンス／知見機能/02_ナレッジ共有/電通_未来・生活者レポート一覧'
os.makedirs(OUT,exist_ok=True)

U=dict(
 mor='https://www.dentsu.com/news-releases/dentsu-launches-new-consumer-vision-study-mothers-of-reinvention',
 man='https://www.dentsu.co.jp/news/release/2026/0416-011033.html',
 ad='https://www.group.dentsu.com/jp/news/release/001668.html',
 f40='https://societe.dentsusoken.com/articles/13497/',
 cli='https://www.dentsu.co.jp/news/release/2026/0311-011012.html',
 med='https://www.dentsu.com/news-releases/dentsu-unveils-key-2026-media-trends-human-truths-in-the-algorithmic-era',
 ct='https://www.group.dentsu.com/jp/news/pdf/dentsu-creative-trends-2026.pdf',
 cmo='https://www.dentsu.com/tw/en/news-releases/26-10-14-dentsu-creatives-2026-cmo-report-making-it-real',
 nav='https://www.dentsu.com/us/en/cmo-navigator',
 des='https://www.dentsu.co.jp/news/release/2026/0702-011060.html',
 qos='https://www.dentsusoken.com/news/release/2026/1019.html',
 wvs='https://www.dentsusoken.com/news/release/2024/1219.html',
 web='https://dentsu-ho.com/articles/9904',
 cv35='https://www.dentsudot.com/sites/dentsu-thought-leadership/ThoughtLeadership/145165/consumer-vision-2035-the-era-of-the-insight-to-foresight-pivot',
 chn='https://www.dentsudot.com/sites/apac/ThoughtLeadership/256045/sports-entertainment-trends-2025-china-focus')
doc=open(W+'/GBC_戦略企画部/GBCインテリジェンス／知見機能/01_AI活用/20260814GBC知見集約プロジェクト/GBC-Knowledge/output/chatgbc_apac_20261117c/arekoko_all_documents.md',encoding='utf-8').read()
m=re.search(r'### インド版未来曼荼羅サンプル（日本語）\.pdf.*?URL: (https://\S+)',doc,re.S); U['ind']=m.group(1)

# 区分, 名称, 日本語名, 発行元, 公表, 対象, 調査対象, 日本語概要, 主な数字, 言語, urlkey
R=[
('2027年以降の予測','Consumer Vision: Mothers of Reinvention','自己変革を生む生活者(仮訳)','dentsu','2026/5/19','今後5〜10年','25市場の消費者3万人、専門家20人','AI時代に生活者が自分を作り替えていく姿を予測。4つの力は「AIとの共生」「人の創意の覚醒」「絶え間ない自己変革」「道しるべとなるブランド」。','87%: 成長を助けるブランドが最も記憶に残る / 78%: 画一的な訴求への許容度が低下','英語','mor'),
('2027年以降の予測','電通未来曼荼羅2026','―','電通と国内電通グループ','2026/4/16','2035年まで','調査ではなく発想ツール','人口・世帯、社会・経済、科学・技術、まち・自然の4分野で、起こり得る変化を整理。経営戦略や新規事業の立案向け。','72テーマ(うち9テーマを刷新)','日本語','man'),
('2027年以降の予測','世界の広告費成長率予測(2026〜2027)','―','電通グループ','2026/5/27','2026〜2027年','56市場の広告費データ','世界の広告費を媒体別に予測。デジタル、リテールメディアが成長を牽引。','成長率 2025年+5.8%、2026年+5.0%、2027年+5.5%','日本語','ad'),
('2027年以降の予測','未来予測2040 ―よりよい社会の実現を目指して― Vol.01','―','電通総研','2026/8/4','2040年まで','識者12人への取材と研究員の分析','気候変動とメンタルヘルス、地域の「結」、AI普及と社会構造、AIネイティブ世代の好奇心の4テーマで、変化・課題・対策を整理。','4テーマ','日本語','f40'),
('2027年以降の予測','気候変動インパクトに関する生活者調査','―','電通','2026/3/11','今後5年','日本の15〜79歳 1万人','気候変動が暮らしの各場面をどう変えるかの見通し。エネルギー、食、健康への影響が上位。','82.3%: 今後5年で影響が強まる / 53.1%: 外出が減る','日本語','cli'),
('年次トレンド','Human Truths in the Algorithmic Era: 2026 Media Trends','アルゴリズム時代の人間の本質(仮訳)','dentsu','2025/10/28','2026年以降','世界のメディア専門家30人の知見','アルゴリズムが浸透しても変わらない「シンプルさ」「つながり」「注意」の3つを軸に、メディアと成長の方向を示す。','3つの本質、9トレンド','英語','med'),
('年次トレンド','Dentsu Creative Trends 2026: Generative Realities','生成される現実(仮訳)','Dentsu Creative','2026年版','2026年','7市場の消費者4,500人','AIの加速への高揚と疲れが同居する中の生活者と文化を読む。現実逃避、AIとの関係、伝統回帰、孤独とつながり、アナログ志向の5トレンド。','70%: 時には現実逃避が必要 / 53%: 私生活でAIチャットを利用','日本語版あり','ct'),
('マーケティング責任者調査','Dentsu Creative 2026 CMO Report: Making It Real','成果に変える(仮訳)','Dentsu Creative','2026/10/14','2026年以降','14市場の意思決定者1,950人','AIへの期待は高いが、関心は測定できる事業成果へ移行。創造性・技術・組織の連携が課題。','71%: AIで市場投入が速くなった / 83%: 生の顧客の声がより重要','英語','cmo'),
('マーケティング責任者調査','2026 CMO Navigator: Rethinking Marketing in the Age of AI','AI時代のマーケティング再考(仮訳)','dentsu','2026年版','2026年','14カ国のマーケティング責任者1,950人以上','AIがマーケティング戦略をどう作り替えるか、成長の戦略要素となったメディアをCMOがどう捉えるかを調査。','1,950人以上','英語','nav'),
('日本の生活者データ','欲望未来指数(第12回 心が動く消費調査)','―','電通 DENTSU DESIRE DESIGN','2026/7/2','調査は2026年5月','日本の15〜74歳 3,000人','消費への欲望を指数化。高水準だった指数は下降。「腕試し」の欲望は上昇。','指数234.0(前回比 -16.0)','日本語','des'),
('日本の生活者データ','クオリティ・オブ・ソサエティ指標2026','―','電通総研','2026/10/19','調査は2026年6月','日本の18〜79歳 1万2,000人','社会の質と人々の意識の定点調査。2026年はAI活用の程度やAIエージェントの受容を追加。','30.9%: AI・ロボットに仕事を奪われる不安(就労者、前年比+7.8pt)','日本語','qos'),
('日本の生活者データ','第8回世界価値観調査 日本版','―','電通総研、同志社大学','2024/12/19','調査は2024年7〜8月','日本の調査(国際共通の調査票)','政治、経済、労働、家族などの価値観を時系列と国際比較で把握。','68.9%: 人生を自由に動かせる(前回比+10.5pt)','日本語','wvs'),
('今後の予定','欲望視点で紐解く2026年消費分析・2027年欲望トレンド予測','―','日経トレンディ × DENTSU DESIRE DESIGN','2026/11/5告知','2027年','ウェビナー','「11の欲望」の枠組みで、2026年のヒットの背景と2027年の欲望トレンドを解説。申込締切は12/1 17:30、先着1,000人。','開催 12/4 14:00〜15:15','日本語','web'),
]
I=[
('社内資料','インド版 中長期未来曼荼羅(サンプル)','―','電通','社内更新 2025/10/17','中長期','―','インド市場の変化を人口・世帯、社会・経済、科学・技術、地球・環境の4領域で整理。','9ページ','日本語','ind'),
('社内資料','電通未来曼荼羅 インドネシア版','―','電通グループ','社内登録 2026/5/20','中長期','―','未来曼荼羅のインドネシア市場版。アレココのナレッジ No.229(中身は未確認)。','―','未確認',None),
('社内資料','Sports & Entertainment Trends 2025: China Focus','中国のスポーツ・エンタメ動向','dentsu','2025/4/17','2025年','―','中国のスポーツとエンタメを、感情的なつながりと文化的な帰属の場として捉え、8つの変化を提示。','73.7%: 若者が感情的なつながりで関与 / 88%: ユーザー投稿を支持','英語','chn'),
('社内資料','中国市場におけるエンターテインメント&スポーツ消費トレンド予測(2025-2026年)','―','dentsu','社内登録 2026/8/2','2025〜2026年','―','中国のエンタメ・スポーツ消費の予測。アレココのナレッジ No.260(中身は未確認)。','―','未確認',None),
('社内資料','Consumer Vision 2035: The Era of the Insight-to-Foresight Pivot','洞察から先見への転換','dentsu','2024年','2035年まで','世界の消費者3万人、専門家20人','技術、文化、生活者、ブランドの10年先を描いた前回版。','3万人','英語(日本語の紹介記事あり)','cv35'),
]

# ---------- Excel
wb=openpyxl.Workbook()
H=['区分','名称','日本語名','発行元','公表','対象期間','調査対象','日本語概要','主な数字','言語','URL']
wid=[18,44,22,22,16,14,24,62,40,12,60]
thin=Side(style='thin',color='D9DDE3')
for n,(title,rows) in enumerate([('公表レポート',R),('社内資料',I)]):
    ws=wb.active if n==0 else wb.create_sheet(); ws.title=title
    ws.append(H)
    for r in rows:
        url=U.get(r[10]) if r[10] else ''
        ws.append(list(r[:10])+[url])
        if url:
            c=ws.cell(ws.max_row,11); c.hyperlink=url
    for i,w in enumerate(wid): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=w
    for row in ws.iter_rows():
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top'); c.border=Border(bottom=thin)
            c.font=Font(name='Meiryo UI',size=11,bold=c.row==1,color='FFFFFF' if c.row==1 else ('0563C1' if c.hyperlink else '303030'))
            if c.row==1: c.fill=PatternFill('solid',fgColor='017A7F')
    ws.freeze_panes='C2'; ws.auto_filter.ref=ws.dimensions
    ws.page_setup.orientation='landscape'; ws.page_setup.paperSize=8; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
    ws.sheet_properties.pageSetUpPr.fitToPage=True
n=wb.create_sheet('注記')
for t in ['作成日: 2026年11月27日','2026年11月27日時点で、タイトルに「2027」を含む年次レポートは未確認。','「仮訳」は公式の邦題ではない。','社内資料は社外提供の可否を要確認。dentsu.dotの記事は社内利用限定の表示あり。','数字を引用する際はURL先の原本を確認。']: n.append([t])
n.column_dimensions['A'].width=90
xlsx=OUT+'/電通_未来・生活者レポート一覧_20261127.xlsx'; wb.save(xlsx)

# ---------- PPTX
p=Presentation(W+'/基礎情報/テンプレートなど/dentsu GTM PowerPoint template-V1-Verdana.pptx')
lst=p.slides._sldIdLst
for s in list(lst):
    p.part.drop_rel(s.get(qn('r:id'))); lst.remove(s)
L=list(p.slide_layouts); cover=L[1]; free=L[68]
DK,RED,TEAL,GREY,SUB,WHITE,PALE=[RGBColor.from_string(x) for x in ['303030','FE5021','017A7F','B0B8C4','5F6673','FFFFFF','E6F2F2']]
def X(v): return Pt(v)
def text(s,x,y,w,h,runs,size=16,color=DK,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,link=None,ls=1.2):
    tb=s.shapes.add_textbox(X(x),X(y),X(w),X(h)); tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    for a in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,a,0)
    for i,t in enumerate(runs if isinstance(runs,list) else [runs]):
        pg=tf.paragraphs[0] if i==0 else tf.add_paragraph(); pg.alignment=align; pg.line_spacing=ls; pg.space_after=Pt(4)
        r=pg.add_run(); r.text=t; f=r.font; f.size=Pt(size); f.color.rgb=color; f.bold=bold; f.name='Verdana'
        e=r._r.get_or_add_rPr().makeelement(qn('a:ea'),{'typeface':'Meiryo UI'}); r._r.get_or_add_rPr().append(e)
        if link: r.hyperlink.address=link
    return tb
def box(s,x,y,w,h,fill=WHITE,shape=MSO_SHAPE.RECTANGLE):
    b=s.shapes.add_shape(shape,X(x),X(y),X(w),X(h)); b.fill.solid(); b.fill.fore_color.rgb=fill; b.line.fill.background(); b.shadow.inherit=False
    return b
def slide(title,lead,sources):
    s=p.slides.add_slide(free); t=s.shapes.title
    t.text=title; t.left,t.top,t.width,t.height=X(35),X(30),X(890),X(40)
    for r in t.text_frame.paragraphs[0].runs: r.font.size=Pt(28)
    if lead: text(s,35,82,890,28,lead,18)
    y=503-12*len(sources)
    for i,(lab,k) in enumerate(sources):
        u=U[k]; shown=u if len(u)<=95 else u.split('/')[2]+'(リンク)'
        text(s,35,y+12*i,860,11,'出典: '+lab+'  '+shown,8,SUB,link=u,ls=1.0)
    return s
def stat(s,x,y,w,num,cap,size=44,h=120):
    box(s,x,y,w,h)
    text(s,x+12,y+10,w-24,58,num,size,RED,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
    text(s,x+12,y+72,w-24,h-76,cap,13,DK,align=PP_ALIGN.CENTER)
def cards(s,y,h,items,x0=35,total=890,hs=18,bs=15):
    n=len(items); g=12; w=(total-g*(n-1))/n
    for i,(head,body) in enumerate(items):
        x=x0+i*(w+g); box(s,x,y,w,h); box(s,x,y,w,5,TEAL)
        text(s,x+12,y+16,w-24,50,head,hs,TEAL,True,ls=1.1)
        text(s,x+12,y+72,w-24,h-80,body,bs,ls=1.3)

s=p.slides.add_slide(cover)
ph={h.placeholder_format.idx:h for h in s.placeholders}
ph[10].text_frame.text='電通の\n未来・生活者レポート'
for pg in ph[10].text_frame.paragraphs:
    for r in pg.runs: r.font.size=Pt(40); ph[12].text_frame.text='2027年以降を読むための調査・予測一覧 | 2026年11月27日'

# map
s=slide('レポートの全体像','世界の生活者を語る中心は「Mothers of Reinvention」',[])
ax0,ax1=330,900; yrs=list(range(2026,2041))
def xp(y): return ax0+(ax1-ax0)*(y-2026)/15
for y in (2026,2027,2030,2035,2040):
    text(s,xp(y),122,60,18,str(y),12,SUB); box(s,xp(y),142,1,300,GREY)
bars=[('世界の生活者','Consumer Vision: Mothers of Reinvention',2027,2037,'今後5〜10年',RED),
('世界の広告費','世界の広告費成長率予測',2026,2028,'〜2027年',TEAL),
('世界のメディア・文化','Media Trends / Creative Trends 2026',2026,2027,'2026年',TEAL),
('日本の社会・事業','電通未来曼荼羅2026',2026,2036,'〜2035年',TEAL),
('日本の社会課題','未来予測2040',2026,2041,'〜2040年',TEAL),
('日本の暮らしと気候','気候変動インパクト生活者調査',2026,2031,'今後5年',TEAL)]
for i,(cat,name,a,b,lab,col) in enumerate(bars):
    y=148+i*50
    text(s,35,y,285,18,cat,12,SUB); text(s,35,y+18,290,20,name,13,DK,True)
    box(s,xp(a),y+8,xp(b)-xp(a),24,col)
    if xp(b)-xp(a)>90: text(s,xp(a),y+8,xp(b)-xp(a),24,lab,13,WHITE,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
    else: text(s,xp(b)+8,y+8,100,24,lab,13,DK,True,anchor=MSO_ANCHOR.MIDDLE)
text(s,35,462,890,20,'2026年11月27日時点で、タイトルに「2027」を含む年次レポートは未確認',13,SUB)

s=slide('Consumer Vision: Mothers of Reinvention','今後5〜10年、生活者はAIとともに自分を作り替えていく',[('dentsu(2026/5/19、英語)','mor')])
stat(s,35,124,289,'3万人','25市場の消費者と専門家20人')
stat(s,336,124,289,'87%','成長を助けてくれるブランドが最も記憶に残る')
stat(s,637,124,288,'78%','画一的な訴求への許容度が低下')
cards(s,260,200,[('AIとの共生\nSymbiotic Systems','AIが道具から、ともに考えるパートナーへ'),('人の創意の覚醒\nIngenuity Awakened','人ならではの発想や工夫が価値に'),('絶え間ない自己変革\nInfinite Reinvention','自分らしさや生き方を何度も作り直す'),('道しるべのブランド\nWayfinder Brands','ブランドに成長や選択の案内役を期待')],hs=15,bs=14)
text(s,35,468,890,18,'4つの力の日本語は仮訳と解説(公式邦題ではない)',12,SUB)

s=slide('電通未来曼荼羅2026','2035年までに起こり得る変化を、事業の発想につなげるツール',[('電通(2026/4/16)','man')])
stat(s,35,124,289,'72','トレンドテーマ'); stat(s,336,124,289,'9','今回刷新したテーマ'); stat(s,637,124,288,'2035','予測の対象年')
cards(s,264,160,[('人口・世帯','世帯や年齢構成の変化'),('社会・経済','働き方、消費、制度の変化'),('科学・技術','AIが意思決定や社会の基盤に'),('まち・自然','都市、地域、環境の変化')])
text(s,35,440,890,44,'海外版: インド版(サンプル)とインドネシア版が社内にあり(社外提供は要確認)',15)

s=slide('世界の広告費成長率予測','2027年の世界の広告費は+5.5%の見込み',[('電通グループ(2026/5/27)','ad')])
cd=CategoryChartData(); cd.categories=['2025年','2026年(予測)','2027年(予測)']; cd.add_series('世界の広告費 前年比(%)',(5.8,5.0,5.5))
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,X(35),X(124),X(560),X(340),cd); c=gf.chart
c.has_legend=False; c.has_title=False; c.value_axis.visible=False; c.value_axis.has_major_gridlines=False; c.value_axis.minimum_scale=0
c.category_axis.tick_labels.font.size=Pt(14); pl=c.plots[0]; pl.has_data_labels=True; d=pl.data_labels; d.number_format='+0.0"%"'; d.number_format_is_linked=False; d.font.size=Pt(20); d.font.bold=True; pl.gap_width=60
se=pl.series[0]; se.format.fill.solid(); se.format.fill.fore_color.rgb=TEAL
stat(s,615,124,310,'1.06兆ドル','2026年の世界の広告費(予測)',36)
stat(s,615,256,310,'約69%','2026年のデジタル比率(予測)')
stat(s,615,388,310,'+12.3%','2026年のリテールメディア成長率',32,100)

s=slide('社会と暮らしの長期予測','日本の社会課題と、気候が変える暮らし',[('電通総研「未来予測2040」(2026/8/4)','f40'),('電通「気候変動インパクトに関する生活者調査」(2026/3/11、日本の1万人)','cli')])
text(s,35,122,430,24,'未来予測2040(電通総研)の4テーマ',18,TEAL,True)
for i,t in enumerate(['気候変動とメンタルヘルス','地域社会における「結」','AI普及による社会構造への影響','AIネイティブ世代の好奇心']):
    y=156+i*74; box(s,35,y,430,64); box(s,35,y,5,64,TEAL); text(s,54,y,400,64,t,17,anchor=MSO_ANCHOR.MIDDLE)
text(s,495,122,430,24,'気候変動インパクト調査(今後5年)',18,TEAL,True)
stat(s,495,156,430,'82.3%','気候変動の影響が強まると予想',h=102)
stat(s,495,268,430,'53.1%','外出する機会が減ると予想',h=102)
box(s,495,380,430,76,PALE); text(s,507,380,406,76,'影響が大きい分野: エネルギー49.8%、食47.1%、健康44.8%',15,anchor=MSO_ANCHOR.MIDDLE)

s=slide('2026 Media Trends','アルゴリズムの時代でも変わらない、人の3つの本質',[('dentsu(2025/10/28、英語)','med')])
for i,(h,b) in enumerate([('シンプルさ','複雑な選択を避け、簡単さを求める'),('つながり','人との交流や共有を求める'),('注意','広告は読まれない前提。注意が最も希少な資源')]):
    x=80+i*290; box(s,x,130,220,220,[TEAL,TEAL,RED][i],MSO_SHAPE.OVAL)
    text(s,x,130,220,220,h,28,WHITE,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
    text(s,x-20,366,260,52,b,15,align=PP_ALIGN.CENTER)
box(s,35,428,890,48,PALE); text(s,35,428,890,48,'9つのトレンドを提示。メディアは創造性・商取引・文化を結ぶ成長の原動力',16,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
text(s,35,479,890,12,'日本語の見出しは仮訳と解説',11,SUB)

s=slide('Creative Trends 2026: Generative Realities','AIの加速への高揚と疲れが同居する生活者',[('Dentsu Creative 日本語版(7市場4,500人、調査は2025年10〜11月)','ct')])
cards(s,122,170,[('Escape Velocity','現実からの脱出。ファンダムやかわいいものに喜びを求める'),('Electric Dreams','AIと見る夢。相談相手がAIに'),('Trad Lives','伝統的な暮らし方への回帰'),('Alone Together','一人の時間が増える中でつながりを探す'),('Analog Futures','アナログや手仕事が未来の価値に')],hs=15,bs=14)
stat(s,35,310,289,'70%','現代生活はストレスが多く、時には現実逃避が必要',h=150)
stat(s,336,310,289,'53%','私生活でAIチャットを利用(日本は37%)',h=150)
stat(s,637,310,288,'63%','一人で過ごす時間が多い',h=150)

s=slide('マーケティング責任者調査','AIへの期待は、測定できる事業成果へ',[('Dentsu Creative「Making It Real」(2026/10/14、英語)','cmo'),('dentsu「2026 CMO Navigator」(英語)','nav')])
text(s,35,122,890,24,'Making It Real(14市場、1,950人)',18,TEAL,True)
stat(s,35,154,289,'71%','AIで市場投入が速くなった(一方、70%は大きなコスト効率化が未達)',h=160)
stat(s,336,154,289,'77%','分断されたエージェンシー体制のせいでコンテンツが力を出せていない',h=160)
stat(s,637,154,288,'83%','自動化が進むほど、生の顧客の声が重要',h=160)
box(s,35,336,890,120); box(s,35,336,5,120,TEAL)
text(s,56,350,850,24,'2026 CMO Navigator: Rethinking Marketing in the Age of AI',18,TEAL,True)
text(s,56,386,850,60,'AI時代のマーケティング戦略の再構築と、成長を担うメディアの役割をCMOに調査(14カ国、1,950人以上)',16)

s=slide('日本の生活者データ','欲望・社会意識・価値観の定点観測',[('電通「欲望未来指数」(2026/7/2、3,000人)','des'),('電通総研「クオリティ・オブ・ソサエティ指標2026」(1.2万人)','qos'),('電通総研・同志社大学「第8回世界価値観調査 日本版」(2024/12/19)','wvs')])
for i,(h,num,cap,body) in enumerate([('欲望未来指数','234.0','消費欲望の指数(前回比 -16.0)','「腕試し」の欲望は上昇し、消費への欲望全体は下降傾向'),('クオリティ・オブ・ソサエティ','30.9%','AI・ロボットに仕事を奪われる不安(就労者)','前年から7.8ポイント増。AIを使いこなせているという回答は29.8%'),('世界価値観調査 日本版','68.9%','人生を自由に動かせると感じる','前回から10.5ポイント増。余暇を重要とする回答は91.6%')]):
    x=35+i*301; box(s,x,122,288,320); box(s,x,122,288,5,TEAL)
    text(s,x+14,138,262,26,h,16,TEAL,True,PP_ALIGN.CENTER)
    text(s,x+14,180,262,60,num,48,RED,True,PP_ALIGN.CENTER)
    text(s,x+14,254,262,48,cap,14,align=PP_ALIGN.CENTER)
    box(s,x+60,314,168,1,GREY)
    text(s,x+16,330,256,100,body,15)

s=slide('今後の予定と社内資料','2027年の欲望トレンドは12月4日のウェビナーで公開予定',[('電通報 ウェビナー告知(2026/11/5)','web'),('dentsu.dot China Focus(社内限定)','chn'),('dentsu.dot Consumer Vision 2035(社内限定)','cv35')])
box(s,35,122,300,310,TEAL)
text(s,50,140,270,60,'12/4',48,WHITE,True,PP_ALIGN.CENTER)
text(s,55,215,260,200,['日経トレンディ × DENTSU DESIRE DESIGN','2026年消費分析・2027年欲望トレンド予測','14:00〜15:15 オンライン','申込締切 12/1 17:30'],15,WHITE)
text(s,355,122,570,24,'社内資料(社外提供は要確認)',18,TEAL,True)
rows=[('資料','内容','言語'),('インド版 未来曼荼羅(サンプル)','インドの中長期変化を4領域で整理','日本語'),('未来曼荼羅 インドネシア版','アレココ No.229(中身は未確認)','未確認'),('China Focus 2025','中国のスポーツ・エンタメの8つの変化','英語'),('中国 消費トレンド予測 2025-26','アレココ No.260(中身は未確認)','未確認'),('Consumer Vision 2035','10年先の技術・文化・生活者(2024年)','英語')]
for i,row in enumerate(rows):
    y=154+i*46
    box(s,355,y,570,42,TEAL if i==0 else PALE)
    for j,(v,x,w) in enumerate(zip(row,(363,592,852),(226,254,70))):
        text(s,x,y,w,42,v,13,WHITE if i==0 else DK,i==0,anchor=MSO_ANCHOR.MIDDLE,ls=1.05)
text(s,35,440,890,22,'広告費予測は昨年12月にも公表。今年の12月版が出れば差し替え',13,SUB)

# cleanup: unused layouts, sections
used={s.slide_layout.part.partname for s in p.slides}
for m_ in p.slide_masters:
    il=m_.slide_layouts._sldLayoutIdLst
    for lid in list(il):
        rid=lid.get(qn('r:id'))
        if m_.part.related_part(rid).partname not in used: il.remove(lid); m_.part.drop_rel(rid)
for ext in p.part._element.iter(qn('p:ext')):
    if ext.get('uri')=='{521415D9-36F7-43E2-AB2F-B90AF26B5E84}': ext.getparent().remove(ext)
for part in list(p.slide_masters)+[l for m_ in p.slide_masters for l in m_.slide_layouts]:
    cs=part._element.find(qn('p:cSld'))
    if cs is not None and cs.get('name','').startswith('0'): cs.set('name',cs.get('name').lstrip('0_ '))
pptx=OUT+'/電通_未来・生活者レポート_20261127.pptx'; p.save(pptx)
print(xlsx); print(pptx)
# QA copies
for i in range(len(p.slides)):
    q=Presentation(pptx); l=q.slides._sldIdLst
    for j,sid in enumerate(list(l)):
        if j!=i: q.part.drop_rel(sid.get(qn('r:id'))); l.remove(sid)
    os.makedirs('qa',exist_ok=True); q.save(f'qa/s{i+1:02d}.pptx')
