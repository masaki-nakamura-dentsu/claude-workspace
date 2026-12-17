#!/usr/bin/env python3
"""写真塾の講義資料にアニメーションを付ける(過去講義と同じ型)。
切り替え: 全ページ フェード0.7秒 / 文字: フェード0.5秒。題名・写真・出典・左上の小見出しは動かさない。
使い方: add_animation.py 入力.pptx 出力.pptx [--click-all 10,18,20-28] [--by-para 10,11,16] [--with "11:3;16:2,4"]
  --click-all 最初の項目もクリックで出すページ(写真を先に見せる)
  --by-para   テキストボックスも段落ごとに出すページ(本文プレースホルダーは常に段落ごと)
  --with      直前の段落と同時に出す段落番号(1始まり)
既存のアニメーションは置き換える。"""
import argparse, re
from lxml import etree
from pptx import Presentation

NS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
TRANSITION = ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
    '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14">'
    f'<p:transition {NS} spd="med" p14:dur="700"><p:fade/></p:transition></mc:Choice>'
    f'<mc:Fallback><p:transition {NS} spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
NO_ANIM_LAYOUTS = ("表紙", "タイトル スライド", "セクション見出し")
CREDIT = re.compile(r"^(写真\s*[:：0-9]|出典)")

def nums(s):
    out = set()
    for part in filter(None, (s or "").split(",")):
        a, _, b = part.partition("-")
        out.update(range(int(a), int(b or a) + 1))
    return out

def targets(slide, by_para, with_prev):
    """[(spid, 段落index|None, 直前と同時か)] を表示順で返す"""
    boxes = []
    for sh in slide.shapes:
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        ph = sh.placeholder_format.idx if sh.is_placeholder else None
        top, left = sh.top / 12700, sh.left / 12700
        if ph == 0 or CREDIT.match(sh.text_frame.text.strip()) or (ph is None and top < 60):
            continue
        boxes.append((round(top / 40), left, sh, ph is not None))
    out = []
    for _, _, sh, is_ph in sorted(boxes, key=lambda b: b[:2]):
        if not (is_ph or by_para):
            out.append((sh.shape_id, None, False))
            continue
        for i, p in enumerate(sh.text_frame.paragraphs):
            if p.text.strip():
                out.append((sh.shape_id, i, p.level > 0 or i + 1 in with_prev))
    return out

def timing(items, click_all):
    n = [2]
    def nid():
        n[0] += 1
        return n[0]
    groups = []
    for it in items:
        if groups and it[2]:
            groups[-1].append(it)
        else:
            groups.append([it])
    auto_first = not click_all and len(groups) > 1
    pars = ""
    for g, group in enumerate(groups):
        auto = g == 0 and auto_first
        cond = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if auto else "")
        outer, inner, effects = nid(), nid(), ""
        for k, (spid, para, _) in enumerate(group):
            node = "withEffect" if (auto or k) else "clickEffect"
            tx = "" if para is None else f'<p:txEl><p:pRg st="{para}" end="{para}"/></p:txEl>'
            tgt = f'<p:tgtEl><p:spTgt spid="{spid}">{tx}</p:spTgt></p:tgtEl>'
            a, b, c = nid(), nid(), nid()
            effects += (f'<p:par><p:cTn id="{a}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="{node}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{b}" dur="1" fill="hold">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{tgt}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set><p:animEffect transition="in" filter="fade"><p:cBhvr>'
                f'<p:cTn id="{c}" dur="500"/>{tgt}</p:cBhvr></p:animEffect></p:childTnLst></p:cTn></p:par>')
        pars += (f'<p:par><p:cTn id="{outer}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{inner}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{effects}'
            '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = "".join(f'<p:bldP spid="{s}" grpId="0"{" build=\"p\"" if para else ""}/>'
                  for s, para in dict((s, p is not None) for s, p, _ in items).items())
    return (f'<p:timing {NS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
        f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{pars}</p:childTnLst></p:cTn>'
        '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--click-all", default=""); ap.add_argument("--by-para", default=""); ap.add_argument("--with", dest="with_", default="")
    a = ap.parse_args()
    assert a.src != a.dst, "別名で保存してください"
    click_all, by_para = nums(a.click_all), nums(a.by_para)
    with_prev = {int(k): nums(v) for k, v in (x.split(":") for x in a.with_.split(";") if x)}
    prs = Presentation(a.src)
    for no, slide in enumerate(prs.slides, 1):
        root = slide._element
        for el in list(root):
            if el.tag in (P + "transition", P + "timing", MC + "AlternateContent"):
                root.remove(el)
        add = [etree.fromstring(TRANSITION)]
        items = [] if slide.slide_layout.name in NO_ANIM_LAYOUTS else targets(slide, no in by_para, with_prev.get(no, set()))
        if items:
            add.append(etree.fromstring(timing(items, no in click_all)))
        ext = root.find(P + "extLst")
        for el in add:
            if ext is None: root.append(el)
            else: ext.addprevious(el)
        print(no, len(items), "click-all" if no in click_all else "")
    prs.save(a.dst)

if __name__ == "__main__":
    main()
