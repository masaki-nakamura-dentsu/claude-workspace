// Photoshop用の仕上げ手順。retouch.py が読み込んで使う。
app.displayDialogs = DialogModes.NO;
app.preferences.rulerUnits = Units.PIXELS;
var c = charIDToTypeID, s = stringIDToTypeID;
function doc(){ return app.activeDocument; }
function topSelect(){ doc().activeLayer = doc().layers[0]; }
function stamp(name){ // 表示中を1枚に結合して最上位に追加
  topSelect(); var l = doc().artLayers.add(); l.name = name; l.move(doc().layers[0], ElementPlacement.PLACEBEFORE); doc().activeLayer = l;
  var d = new ActionDescriptor(); d.putBoolean(c("Dplc"), true); executeAction(s("mergeVisible"), d, DialogModes.NO); return doc().activeLayer; }
function invertMask(){ executeAction(c("Invr"), undefined, DialogModes.NO); }
function curves(name, pts){
  topSelect();
  var desc=new ActionDescriptor(), ref=new ActionReference(); ref.putClass(c("AdjL")); desc.putReference(c("null"),ref);
  var d2=new ActionDescriptor(), d3=new ActionDescriptor(), list=new ActionList(), d4=new ActionDescriptor(), r=new ActionReference();
  r.putEnumerated(c("Chnl"),c("Chnl"),c("Cmps")); d4.putReference(c("Chnl"),r);
  var pl=new ActionList();
  for (var i=0;i<pts.length;i++){ var p=new ActionDescriptor(); p.putDouble(c("Hrzn"),pts[i][0]); p.putDouble(c("Vrtc"),pts[i][1]); pl.putObject(c("Pnt "),p); }
  d4.putList(c("Crv "),pl); list.putObject(c("CrvA"),d4); d3.putList(c("Adjs"),list);
  d2.putObject(c("Type"),c("Crvs"),d3); desc.putObject(c("Usng"),c("AdjL"),d2);
  executeAction(c("Mk  "),desc,DialogModes.NO); doc().activeLayer.name=name; return doc().activeLayer; }
function loadLuminosity(){
  var d=new ActionDescriptor(), r=new ActionReference(); r.putProperty(c("Chnl"),c("fsel")); d.putReference(c("null"),r);
  var r2=new ActionReference(); r2.putEnumerated(c("Chnl"),c("Chnl"),c("RGB ")); d.putReference(c("T   "),r2); executeAction(c("setd"),d,DialogModes.NO); }
function saveSel(name){ var ch=doc().channels.add(); ch.name=name; ch.kind=ChannelType.MASKEDAREA; ch.kind=ChannelType.SELECTEDAREA; doc().selection.store(ch); return ch; }
function backToComposite(){ doc().activeChannels = doc().componentChannels; }
// 輝度マスク Lights1-3 / Darks1-3 / Midtones をアルファチャンネルに作る
function lumaMasks(){
  var names=[["Lights",false],["Darks",true]];
  for (var k=0;k<2;k++){
    loadLuminosity(); if (names[k][1]) doc().selection.invert();
    var base=saveSel(names[k][0]+"1"); backToComposite();
    var prev=base;
    for (var n=2;n<=3;n++){ doc().selection.load(prev); doc().selection.load(base, SelectionType.INTERSECT);
      prev=saveSel(names[k][0]+n); backToComposite(); doc().selection.deselect(); }
    doc().selection.deselect();
  }
  doc().selection.selectAll();
  doc().selection.load(doc().channels.getByName("Lights2"), SelectionType.DIMINISH);
  doc().selection.load(doc().channels.getByName("Darks2"), SelectionType.DIMINISH);
  saveSel("Midtones"); backToComposite(); doc().selection.deselect(); topSelect(); }
// 輝度マスク越しのカーブ(amount: +で明るく, -で暗く, 中点の移動量)
function lumaCurve(mask, amount){
  doc().selection.load(doc().channels.getByName(mask));
  curves((amount>=0?"Dodge ":"Burn ")+mask, [[0,0],[128,128+amount],[255,255]]); doc().selection.deselect(); }
// 楕円の局所ドッジ/バーン。x,y,rx,ry は画像に対する 0-1。feather は長辺比
function spot(x,y,rx,ry,amount,feather){
  var W=doc().width.value, H=doc().height.value, pts=[];
  for (var i=0;i<72;i++){ var a=i/72*Math.PI*2; pts.push([(x+rx*Math.cos(a))*W,(y+ry*Math.sin(a))*H]); }
  doc().selection.select(pts);
  doc().selection.feather(UnitValue(Math.max(1,Math.min(250,Math.max(W,H)*(feather||0.04))),"px"));
  curves((amount>=0?"Dodge spot":"Burn spot"), [[0,0],[128,128+amount],[255,255]]); doc().selection.deselect(); }
// 手塗り用の D&B レイヤー(黒マスク付きカーブ2枚)
function dbLayers(){ curves("Dodge(白で塗る)",[[0,0],[118,148],[255,255]]); invertMask(); curves("Burn(白で塗る)",[[0,0],[138,108],[255,255]]); invertMask(); }
function vignette(amount){ // 周辺を落とす
  var W=doc().width.value,H=doc().height.value,pts=[];
  for (var i=0;i<72;i++){ var a=i/72*Math.PI*2; pts.push([(0.5+0.55*Math.cos(a))*W,(0.5+0.55*Math.sin(a))*H]); }
  doc().selection.select(pts); doc().selection.feather(UnitValue(Math.min(250,Math.max(W,H)*0.12),"px")); doc().selection.invert();
  curves("Vignette",[[0,0],[128,128-amount],[255,255-Math.round(amount/2)]]); doc().selection.deselect(); }
function applyImageFrom(layerName){
  var d=new ActionDescriptor(), d1=new ActionDescriptor(), ref=new ActionReference();
  ref.putEnumerated(c("Chnl"),c("Chnl"),c("RGB ")); ref.putName(c("Lyr "),layerName); d1.putReference(c("T   "),ref);
  var sixteen = doc().bitsPerChannel==BitsPerChannelType.SIXTEEN;
  d1.putEnumerated(c("Clcl"),c("Clcn"),sixteen?c("Add "):c("Sbtr")); d1.putBoolean(c("Invr"),sixteen);
  d1.putDouble(c("Scl "),2.0); d1.putInteger(c("Ofst"),sixteen?0:128);
  d.putObject(c("With"),c("Clcl"),d1); executeAction(c("AppI"),d,DialogModes.NO); }
// 周波数分離。radius省略時は長辺6000pxで8px相当
function freqSep(radius){
  radius = radius || Math.max(2, Math.max(doc().width.value,doc().height.value)/750);
  var base=stamp("fs base");
  var low=base.duplicate(); low.name="Color_Low"; var high=base.duplicate(); high.name="Texture_High";
  high.move(low, ElementPlacement.PLACEBEFORE);
  high.visible=false; doc().activeLayer=low; low.applyGaussianBlur(radius);
  high.visible=true; doc().activeLayer=high; applyImageFrom("Color_Low"); high.blendMode=BlendMode.LINEARLIGHT;
  var g=doc().layerSets.add(); g.name="FrequencySeparation"; g.move(doc().layers[0], ElementPlacement.PLACEBEFORE);
  low.move(g, ElementPlacement.INSIDE); high.move(low, ElementPlacement.PLACEBEFORE); base.remove();
  topSelect(); }
// Orton(にじみ)。DPReviewの手順: ぼかし(61MPで約37px)→黒15/白245→不透明度10-20%。逆光シルエットや硬い輪郭ではハローになる
function orton(opacity, radius){
  radius = radius || Math.max(doc().width.value,doc().height.value)/250;
  var l=stamp("Orton"); l.applyGaussianBlur(Math.min(250,radius)); l.adjustLevels(15,245,1.0,0,255); l.opacity=opacity||12; }
// 大半径アンシャープマスクで抜けを戻す(Cambridge in Colour: 量5-20%, 半径30-100px, しきい値0)
function localContrast(amount, radius){ var l=stamp("LocalContrast"); l.applyUnSharpMask(amount||10, radius||60, 0); }
// LABでa/bを広げて色分離を強める(Dan Margulis)。strength=端の切り詰め量(10-30)
function labBoost(strength, opacity){
  var main=doc(), st=stamp("LabBoost"), tmp=app.documents.add(main.width, main.height, main.resolution, "lab_tmp", NewDocumentMode.RGB, DocumentFill.TRANSPARENT, 1.0, main.bitsPerChannel, main.colorProfileName);
  app.activeDocument=main; var moved=st.duplicate(tmp, ElementPlacement.PLACEATBEGINNING); st.remove();
  app.activeDocument=tmp; tmp.flatten(); tmp.changeMode(ChangeMode.LAB);
  var k=strength||18;
  for (var i=1;i<=2;i++){ tmp.activeChannels=[tmp.channels[i]]; tmp.activeLayer.adjustLevels(k,255-k,1.0,0,255); }
  tmp.activeChannels=[tmp.channels[0],tmp.channels[1],tmp.channels[2]]; tmp.changeMode(ChangeMode.RGB);
  tmp.activeLayer.duplicate(main, ElementPlacement.PLACEATBEGINNING); tmp.close(SaveOptions.DONOTSAVECHANGES);
  app.activeDocument=main; main.activeLayer=main.layers[0]; main.layers[0].name="LabBoost"; main.layers[0].blendMode=BlendMode.COLORBLEND; main.layers[0].opacity=opacity||60; }
// ゾーンマスク(Tony Kuyper型)。center=0/64/128/192/255 付近の明るさだけを持ち上げ/落とす
function zoneCurve(center, amount){
  var l=stamp("zone tmp"); l.desaturate();
  var pts = center<=0 ? [[0,255],[64,0],[255,0]] : center>=255 ? [[0,0],[191,0],[255,255]]
    : [[0,0],[Math.max(1,center-64),0],[center,255],[Math.min(254,center+64),0],[255,0]];
  l.adjustCurves(pts); loadLuminosity(); var name="Zone"+center; saveSel(name); backToComposite(); doc().selection.deselect(); l.remove(); topSelect();
  doc().selection.load(doc().channels.getByName(name)); curves((amount>=0?"Dodge ":"Burn ")+name, [[0,0],[128,128+amount],[255,255]]); doc().selection.deselect(); }
function hexColor(hex){ var col=new SolidColor(); col.rgb.hexValue=hex; return col; }
// 明部/暗部に別々の色を薄く乗せる(スプリット調色)。mask: Lights1 / Darks1 など(lumaMasks後)
function tint(mask, hex, opacity){
  topSelect(); var l=doc().artLayers.add(); l.name="Tint "+mask+" "+hex; l.move(doc().layers[0], ElementPlacement.PLACEBEFORE); doc().activeLayer=l;
  doc().selection.load(doc().channels.getByName(mask)); doc().selection.fill(hexColor(hex)); doc().selection.deselect();
  l.blendMode=BlendMode.SOFTLIGHT; l.opacity=opacity||25; }
// 光の描き足し(Ryan Dyar / Max Rive型のグロー)。自然風景系コンテストでは無かった光の追加は失格
function glow(x,y,r,hex,opacity){
  var W=doc().width.value,H=doc().height.value,R=r*Math.max(W,H),pts=[];
  for (var i=0;i<72;i++){ var a=i/72*Math.PI*2; pts.push([x*W+R*Math.cos(a),y*H+R*Math.sin(a)]); }
  topSelect(); var l=doc().artLayers.add(); l.name="Glow"; l.move(doc().layers[0], ElementPlacement.PLACEBEFORE); doc().activeLayer=l;
  doc().selection.select(pts); doc().selection.fill(hexColor(hex||"ffd9a0")); doc().selection.deselect();
  l.applyGaussianBlur(Math.min(250,R*0.6)); l.blendMode=BlendMode.SCREEN; l.opacity=opacity||20; }
// ハイパスによる出力シャープ
function sharpen(radius, opacity){
  var l=stamp("OutputSharpen"); l.applyHighPass(radius||0.7); l.blendMode=BlendMode.OVERLAY; l.opacity=opacity||40; }
// コンテンツに応じた塗りで小さなゴミ・吹き出物を除去(x,y,r は 0-1, rは長辺比)
function heal(list){
  var l=stamp("Heal"), W=doc().width.value,H=doc().height.value;
  for (var k=0;k<list.length;k++){ var x=list[k][0]*W,y=list[k][1]*H,r=list[k][2]*Math.max(W,H),pts=[];
    for (var i=0;i<36;i++){ var a=i/36*Math.PI*2; pts.push([x+r*Math.cos(a),y+r*Math.sin(a)]); }
    doc().activeLayer=l; doc().selection.select(pts);
    var d=new ActionDescriptor(); d.putEnumerated(c("Usng"),c("FlCn"),s("contentAware")); executeAction(c("Fl  "),d,DialogModes.NO);
    doc().selection.deselect(); } }
// 書き出し(元の文書は変えず複製して処理)
function exportJpg(path, longEdge, profile, maxMB, quality, sharp){
  var src=doc(), dup=src.duplicate("export", true); app.activeDocument=dup;
  var L=Math.max(dup.width.value,dup.height.value);
  if (longEdge && L>longEdge){ var k=longEdge/L; dup.resizeImage(UnitValue(Math.round(dup.width.value*k),"px"),undefined,undefined,ResampleMethod.BICUBICSHARPER); }
  if (sharp){ sharpen(0.7, sharp); dup.flatten(); } // 出力シャープは縮小後
  dup.convertProfile(profile||"sRGB IEC61966-2.1", Intent.RELATIVECOLORIMETRIC, true, true);
  dup.bitsPerChannel=BitsPerChannelType.EIGHT;
  while (dup.channels.length>3){ dup.channels[dup.channels.length-1].remove(); }
  var q=quality||11, f=new File(path);
  while(true){ var o=new JPEGSaveOptions(); o.quality=q; o.embedColorProfile=true; dup.saveAs(f,o,true);
    f=new File(path); if(!maxMB || f.length<=maxMB*1000000 || q<=5) break; q--; }
  var info=dup.width.value+"x"+dup.height.value+" q"+q+" "+(f.length/1000000).toFixed(2)+"MB";
  dup.close(SaveOptions.DONOTSAVECHANGES); app.activeDocument=src; return info; }
function savePsd(path){ var o=new PhotoshopSaveOptions(); o.layers=true; o.alphaChannels=true; o.embedColorProfile=true; doc().saveAs(new File(path),o,true); }
function focusStack(paths){
  var base=app.open(new File(paths[0])); base.activeLayer.name="f0";
  for (var i=1;i<paths.length;i++){ var d=app.open(new File(paths[i])); d.activeLayer.duplicate(base, ElementPlacement.PLACEATBEGINNING); d.close(SaveOptions.DONOTSAVECHANGES); app.activeDocument=base; base.layers[0].name="f"+i; }
  if (base.layers[base.layers.length-1].isBackgroundLayer) base.layers[base.layers.length-1].isBackgroundLayer=false;
  function selAll(){ var ref=new ActionReference(); ref.putEnumerated(c("Lyr "),c("Ordn"),c("Trgt")); var d=new ActionDescriptor(); d.putReference(c("null"),ref); executeAction(s("selectAllLayers"),d,DialogModes.NO); }
  selAll();
  var al=new ActionDescriptor(), r=new ActionReference(); r.putEnumerated(c("Lyr "),c("Ordn"),c("Trgt")); al.putReference(c("null"),r);
  al.putEnumerated(c("Usng"),c("ADSt"),s("ADSContent")); al.putEnumerated(c("Aply"),s("projection"),c("Auto")); executeAction(c("Algn"),al,DialogModes.NO);
  var bl=new ActionDescriptor(); bl.putEnumerated(c("Aply"),s("autoBlendType"),s("maxDOF")); bl.putBoolean(s("colorCorrection"),true); executeAction(s("mergeAlignedLayers"),bl,DialogModes.NO);
  return base; }
