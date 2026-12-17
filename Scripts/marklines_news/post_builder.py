"""Teamsチャンネル「ニュースレターアーカイブ」への手動投稿用の本文(前任者の投稿と同形式)を作る。
JA: <strong>＜セクション＞</strong> / <strong>見出し</strong> / ・要約1段落(セクション間は&nbsp;) → 区切り線 → EN: 同構成(要約は<ul><li>)。件名=YY年M月D日アーカイブ。中国語なし。
要約・英訳は会社Dify(sonnet)。結果は state/post_YYYYMMDD.json にキャッシュ。"""
import json, os, re, html, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__))
SEC_EN = {"＜日本＞": "＜Japan＞", "＜中国＞": "＜China＞", "＜APAC (中国以外)＞": "＜APAC (excluding China)＞", "＜アメリカス、EMEA＞": "＜Americas, EMEA＞"}
SYS = ("あなたは自動車業界ニュースの編集者です。MarkLinesの記事を、社内ニュースレター用に要約・英訳します。"
       "日本語要約は記事の要点(誰が・何を・数字・今後)を1段落、2〜4文、全体で150〜260字、「である調」(〜した。〜する見通しである。)。冒頭の「・」や出典は書かない。"
       "固有名詞・数字は本文のとおり。英訳は自然なビジネス英語で、見出しは英字ニュースの見出し調(Title Case)、要約は日本語要約の忠実な訳。")
def _one(llm, sec, arts):
    body = "\n\n".join(f"### id={a['id']}\n見出し: {a['title']}\n本文:\n{chr(10).join(a['ja'])[:3500]}" for a in arts)
    p = ("次の記事ごとに、JSON配列だけを出力してください(説明文・コードフェンス不要)。\n"
         '形式: [{"id":"…","ja":"日本語要約","en_title":"英語見出し","en":"英語要約"}, …]\n\n' + body)
    for _ in range(3):
        r = llm(p, SYS)
        try:
            m = re.search(r"\[.*\]", r, re.S); j = json.loads(m.group(0))
            if {x["id"] for x in j} >= {a["id"] for a in arts} and all(x.get("ja") and x.get("en") and x.get("en_title") for x in j): return j
        except Exception: pass
    raise RuntimeError("投稿用の要約生成に失敗: " + sec)
def summarize(items, llm, cache):
    if os.path.exists(cache): return json.load(open(cache))
    secs = {}
    for i in items: secs.setdefault(i["sec"], []).append({"id": i["id"], "title": i["title"], "ja": i["ja"]})
    res = {}
    with cf.ThreadPoolExecutor(4) as ex:
        for j in ex.map(lambda kv: _one(llm, kv[0], kv[1]), secs.items()):
            for x in j: res[x["id"]] = x
    json.dump(res, open(cache, "w"), ensure_ascii=False, indent=1); return res
def build(items, res, secs_order):
    """戻り値: (html, text)"""
    H = []; T = []; e = html.escape
    def block(lang):
        first = True
        for sec in secs_order:
            its = [i for i in items if i["sec"] == sec]
            if not its: continue
            if not first: H.append("<p>&nbsp;</p>"); T.append("")
            first = False
            h = sec if lang == "ja" else SEC_EN[sec]
            H.append(f"<p><strong>{e(h)}</strong></p>"); T.append(h)
            for i in its:
                r = res[i["id"]]; title = i["title"] if lang == "ja" else r["en_title"]; body = r["ja"] if lang == "ja" else r["en"]
                H.append(f"<p><strong>{e(title)}</strong></p>"); T.append(title)
                if lang == "ja": H.append(f"<p>・{e(body)}</p>"); T.append("・" + body)
                else: H.append(f"<ul><li>{e(body)}</li></ul>"); T.append("・" + body)
                T.append("")
    block("ja"); jh, jt = "".join(H), "\n".join(T); H.clear(); T.clear()
    block("en"); eh, et = "".join(H), "\n".join(T)
    return (jh, jt), (eh, et)   # 日本語版 / 英語版(Teamsの1メッセージ上限のため2通に分ける)
def subject(today):  # 20261214 -> 26年12月14日アーカイブ
    return f"{today[2:4]}年{int(today[4:6])}月{int(today[6:8])}日アーカイブ"
