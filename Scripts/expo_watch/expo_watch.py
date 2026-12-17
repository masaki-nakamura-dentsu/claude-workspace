#!/usr/bin/env python3
"""ベオグラード万博(Expo 2027)の日次ウォッチ。
claude -p (WebSearch/WebFetch)で現地メディア・公式情報を集め、
レポートをDropboxに保存し、要点をTeamsに送る。既報のURLは state.json で除外する。
パラメータ(2026-10-26設定): 毎日9:00 / 現地メディア+公式優先 / 新着のみ報告。"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "browser_common")); from newtab import new_tab, new_tab_async
import json, re, subprocess, sys, os
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path.home() / "dentsuDropbox Dropbox/中村正樹"
REPORT_DIR = ROOT / "Work/Client/Serbia_Expo/日次レポート"
STATE = HERE / "state.json"
LOG = Path.home() / "expo_watch_logs"
sys.path.insert(0, str(ROOT / ".claude-sync/Scripts/notify"))
from teams_notify import notify

JOB = "万博ウォッチ"
JST = timezone(timedelta(hours=9))
CLAUDE = str(Path.home() / ".local/bin/claude")

PROMPT = """あなたはベオグラード国際博覧会(EXPO 2027 Belgrade, 2027/5/15-8/15, 会場はスルチン地区)の情報収集担当です。
今日は {today}。WebSearchとWebFetchで、**直近{days}日以内に出た情報**を集めてください。最低でも10回以上、キーワードと媒体を変えて検索し、各媒体の記事ページも実際に開いて日付と内容を確認すること。

## 優先順位
1. 公式情報(最優先): Expo 2027公式サイト(expo2027belgrade.rs / expo2027.rs等)、セルビア政府・関係省庁(srbija.gov.rs 等)、Expo 2027運営会社、Infrastruktura železnice Srbije / Srbijavoz(鉄道)、ベオグラード市、空港(Nikola Tesla)、JETRO・外務省・在セルビア日本大使館(日本館関連)。
2. 現地メディア: RTS, Tanjug, Beta, B92, N1, Blic, Politika, Danas, Novosti, Informer, RTV, Nova.rs, Ekspres, Kurir, Mondo, Beograd.rs 等。
3. 英語の報道は補足のみ。
4. 日本関連(日本館・日本政府・日本企業・日本語報道)は下記の「日本関連の必須検索」を必ず実施すること。
検索はセルビア語(ラテン文字・キリル文字の両方)で行うこと。例: "Expo 2027", "Ekspo 2027", "Експо 2027", "Expo voz", "pruga Expo", "metro Beograd Expo", "Surčin Expo događaji", "program Expo 2027", "Japanski paviljon", "nacionalni dani Expo", "Expo 2027 ulaznice", "Expo 2027 saobraćaj".

## 日本関連の必須検索(毎回、現地メディア検索とは別に最低4回実施。見つからなくても省略しない)
- 日本語で検索: "ベオグラード万博 日本館", "ベオグラード国際博覧会 2027 日本", "EXPO 2027 Belgrade 日本参加", "セルビア万博 日本パビリオン", "ベオグラード万博 JETRO", "ベオグラード万博 外務省 / 経済産業省", "セルビア 万博 日本企業 出展", "セルビア 万博 在セルビア日本大使館"
- セルビア語/英語で検索: "Japanski paviljon Expo 2027", "Јапан Експо 2027", "Japan pavilion Expo 2027 Belgrade", "Japan Expo 2027 Srbija ambasada Japana", "JETRO Belgrade Expo"
- 確認先: 外務省、経産省、JETRO、在セルビア日本大使館、日本館公式サイト/SNS、日本語の主要報道(NHK, 日経, 共同, 時事, 産経, 読売, 朝日, 毎日)、業界紙・広告・イベント系媒体、日本企業のプレスリリース。
- 日本館の設計・施工者・出展企業・テーマ・予算・工程・イベント、日本人向け渡航情報、日本セルビア関係(要人往来・経済協力・文化交流)も対象。
- 日本関連は category を「日本館・参加国」とし、他カテゴリに分類できる記事でも日本に関わるものはこちらを優先する。

## 外務省・経産省の必須検索(毎回、最低3回)
- "外務省 ベオグラード国際博覧会 日本館", "経済産業省 ベオグラード万博 日本館", "site:mofa.go.jp ベオグラード 万博", "site:meti.go.jp ベオグラード 博覧会", "ベオグラード万博 日本政府 参加 閣議", "ベオグラード万博 補正予算 / 予算案"。
- 外務省・経産省の報道発表、大臣会見、政府参加決定、予算・体制の変更、調達・公募の記載を対象に category は「日本館・参加国」。

## 特に知りたいこと
会期中の交通(鉄道・電車・地下鉄/BG Voz/シャトル・空港アクセス・道路)、開催イベント・文化プログラム・ナショナルデー、チケット・開場時間、会場建設の進捗・遅延、参加国館(特に日本館)、宿泊・治安・規制、ビザ、運営体制・人事・予算の変化。

## 除外(すでに報告済みのURL。同じ記事は載せない)
{seen}

## 出力
次のJSONだけを出力(前後に説明文やコードフェンスを付けない)。見つからなければ items は空配列。
{{"items":[{{"category":"交通|イベント|チケット・運営|建設進捗|日本館・参加国|その他",
"official":true/false(発信元が公式機関なら true),
"headline_ja":"日本語の見出し(40字以内)",
"summary_ja":"何が決まった/起きたか。日付・数字・固有名詞を含め2〜3文。です・ます調",
"highlight":"summary_ja内にそのまま含まれる最重要フレーズ(日付や数字など、15字以内)",
"implication_ja":"日本館・来場者・現地運営にとって何を意味するか(1文、推測は『〜とみられる』)",
"source":"媒体名または機関名","published":"YYYY-MM-DD(不明なら空)","url":"記事URL","lang":"sr|en|ja"}}],
"headline_summary":["今日の要点を各40字以内で最大3つ"],
"note":"検索で不確かだった点を1文(任意)"}}
事実だけを書き、推測は「〜とみられる」と明示。URLは実際に確認できたものだけ。"""


def load_state():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {"seen": []}


def run_claude(prompt):
    # 会社Macは直接の外部接続が通らないため、WebFetch/curl用に社内プロキシを渡す(localhostは除外)
    env = dict(os.environ)
    px = "http://proxy1.dentsu.co.jp:8080"
    env.update(http_proxy=px, https_proxy=px, HTTP_PROXY=px, HTTPS_PROXY=px,
               no_proxy="localhost,127.0.0.1", NO_PROXY="localhost,127.0.0.1")
    r = subprocess.run(
        [CLAUDE, "-p", prompt, "--allowedTools", "WebSearch", "WebFetch", "Bash(curl:*)", "--no-session-persistence"],
        capture_output=True, text=True, timeout=1500, cwd=str(HERE), env=env)
    if r.returncode != 0:
        raise RuntimeError(f"claude exit {r.returncode}: {r.stderr[-500:] or r.stdout[-500:]}")
    return r.stdout


def parse(out):
    m = re.search(r"\{.*\}", out, re.S)
    if not m:
        raise ValueError("JSONが見つからない: " + out[:300])
    return json.loads(m.group(0))


# ---- JETRO調達情報(入札・公募・意見招請)の直接クロール(2026-11-17追加) ----
JETRO_BASE = "https://www.jetro.go.jp"
JETRO_LISTS = [("入札", "/procurement/bid/"), ("公募", "/procurement/publicoffer/"), ("意見招請", "/procurement/opinion/")]
JETRO_KW = re.compile("ベオグラード|セルビア|Belgrade")


def _fetch(url):
    # Pythonのurllibは社内プロキシの証明書で検証失敗するため、curl(OSの証明書)で取得する
    px = "http://proxy1.dentsu.co.jp:8080"
    r = subprocess.run(["curl", "-sL", "-m", "30", "--fail", "-x", px, "-A", "Mozilla/5.0", url],
                       capture_output=True, timeout=45)
    if r.returncode != 0:
        raise RuntimeError(f"curl exit {r.returncode}: {url}")
    return r.stdout.decode("utf-8", "replace")


def _text(h):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t).replace("&nbsp;", " ").replace("&amp;", "&")
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t\u3000]+", " ", t))


def collect_jetro():
    """JETRO調達情報の一覧から『ベオグラード』を含む案件を拾い、詳細ページを要約項目にする。
    案件ページの中身(落札結果の追記など)が変わったら再報告するため、dedupeキーは URL#内容ハッシュ。"""
    import hashlib
    items, errs = [], []
    for kind, path in JETRO_LISTS:
        try:
            h = _fetch(JETRO_BASE + path)
        except Exception as e:
            errs.append(f"{kind}一覧: {e!r}"); continue
        found = {}
        for m in re.finditer(r'<a[^>]+href="(/procurement/[^"#]+\.html)"[^>]*>(.*?)</a>', h, re.S):
            title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if JETRO_KW.search(title):
                found[m.group(1)] = title
        for href, title in found.items():
            try:
                t = _text(_fetch(JETRO_BASE + href))
            except Exception as e:
                errs.append(f"{title}: {e!r}"); continue
            a = t.find("カテゴリー"); b = t.find("ジェトロ公式SNS")
            body = t[a:b] if 0 <= a < b else t[:1500]
            body = re.sub(r"\n調達情報\n.*$", "", body, flags=re.S)           # 末尾のパンくず
            body = re.sub(r"(入札|公募)に関する詳細については.*?参照ください。", "", body, flags=re.S)
            flat = " / ".join(x.strip() for x in body.split("\n") if x.strip())
            hs = hashlib.md5(flat.encode()).hexdigest()[:8]
            res = "入札結果" in flat or "落札者" in flat
            hl = re.search(r"落札者 / ([^/]+?) / ", flat)
            items.append({
                "category": "日本館・参加国", "official": True,
                "headline_ja": f"JETRO{kind}: {title.replace('「2027年ベオグラード国際博覧会」','')}" + ("(結果公表)" if res else ""),
                "summary_ja": flat[:600],
                "highlight": (re.split("[（(]", hl.group(1).strip())[0] if hl else ""),
                "implication_ja": "日本館の発注・運営体制に関わる公式情報です。",
                "source": "JETRO 調達情報", "published": "", "url": JETRO_BASE + href,
                "key": f"{JETRO_BASE + href}#{hs}", "lang": "ja"})
    return items, errs


# ---- 外務省・経産省の調達情報(2026-11-17追加) ----
GOV_KW = re.compile("ベオグラード|セルビア|博覧会|万博|EXPO|日本館|Belgrade", re.I)
MOFA_BASE = "https://www.mofa.go.jp/mofaj/annai/shocho/chotatsu/"
MOFA_PAGES = [f"chotatsu_info{n}.html" for n in range(1, 10)] + ["pagew_000001_00005.html", "kyoso/index.html", "zuii/index.html"]
METI_BASE = "https://www.meti.go.jp"
METI_PAGES = {"入札情報": "/information_2/publicoffer/00_bid_news_list.html",
              "入札・契約結果": "/information_2/publicoffer/R_00_bid_news_list.html",
              "公募情報": "/information/publicoffer/kobo.html",
              "公募予告": "/information/publicoffer/kobo_yokoku/index.html",
              "公示情報": "/information/publicoffer/koji.html"}


def _gov_item(org, kind, title, url):
    import hashlib
    title = re.sub(r"\s+", " ", title).strip()
    return {"category": "日本館・参加国", "official": True,
            "headline_ja": f"{org}{kind}: {title[:50]}", "summary_ja": f"{org}の調達情報({kind})に「{title[:120]}」が掲載されました。",
            "highlight": "", "implication_ja": "日本館・万博関連の調達・公示です。内容は出典で確認してください。",
            "source": f"{org} 調達情報", "published": "", "url": url,
            "key": f"{url}#{hashlib.md5(title.encode()).hexdigest()[:8]}", "lang": "ja"}


def collect_mofa():
    """外務省の調達情報ページ(公募・落札・意見招請・競争入札/随意契約の公表)からキーワード行を拾う。"""
    items, errs = [], []
    for pg in MOFA_PAGES:
        try:
            h = _fetch(MOFA_BASE + pg)
        except Exception as e:
            errs.append(f"外務省 {pg}: {e!r}"); continue
        seen_t = set()
        for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h, re.S):
            t = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if GOV_KW.search(t) and t not in seen_t:
                seen_t.add(t); href = m.group(1)
                url = href if href.startswith("http") else "https://www.mofa.go.jp" + href if href.startswith("/") else MOFA_BASE + href
                items.append(_gov_item("外務省", "", t, url))
        for line in _text(h).split("\n"):
            line = line.strip()
            if GOV_KW.search(line) and line not in seen_t and len(line) < 200:
                seen_t.add(line); items.append(_gov_item("外務省", "", line, MOFA_BASE + pg))
    return items, errs


def collect_meti():
    """経産省はWAFで通常のcurlが弾かれるため、共有ボットブラウザ(CDP 9226)の通常ブラウザ操作で開く(新規タブ→終了時に閉じる)。"""
    from playwright.sync_api import sync_playwright
    items, errs = [], []
    with sync_playwright() as p:
        b = p.chromium.connect_over_cdp(BOT_CDP)
        pg = new_tab(b.contexts[0])
        pg.on("dialog", lambda d: d.dismiss())
        try:
            for kind, path in METI_PAGES.items():
                try:
                    pg.goto(METI_BASE + path, timeout=45000, wait_until="domcontentloaded"); pg.wait_for_timeout(4000)
                    if "METI" not in pg.title():
                        raise RuntimeError(f"想定外のページ: {pg.title()!r}")
                    rows = pg.eval_on_selector_all("a", "els=>els.map(a=>[a.innerText.trim(), a.href])")
                    seen_t = set()
                    for t, href in rows:
                        if GOV_KW.search(t) and t not in seen_t:
                            seen_t.add(t); items.append(_gov_item("経産省", kind, t, href))
                    for line in pg.inner_text("body").split("\n"):
                        line = line.strip()
                        if GOV_KW.search(line) and line not in seen_t and len(line) < 200:
                            seen_t.add(line); items.append(_gov_item("経産省", kind, line, METI_BASE + path))
                except Exception as e:
                    errs.append(f"経産省 {kind}: {e!r}"[:200])
        finally:
            pg.close()
    return items, errs


HEAD_C, HL_C, IMP_C = "#5B2D90", "#C0261E", "#1B6E3C"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_html(items, data, heading, first, rp):
    P = [f'<p style="font-size:17px;"><b>{esc(heading)}</b></p>']
    pts = data.get("headline_summary") or []
    if pts:
        P.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in pts[:3]) + "</ul>")
    P.append(f"<p>新着 {len(items)} 件(公式 {sum(1 for i in items if i.get('official'))} / 報道 {sum(1 for i in items if not i.get('official'))})</p><p>&nbsp;</p>")
    for n, i in enumerate(items):
        tag = "公式" if i.get("official") else "報道"
        P.append(f'<h2><span style="color:{HEAD_C};">■ [{esc(i.get("category",""))}] {esc(i.get("headline_ja",""))}</span></h2>')
        body = esc(i.get("summary_ja", ""))
        hl = esc(i.get("highlight", ""))
        if hl and hl in body:
            body = body.replace(hl, f'<span style="color:{HL_C}; font-weight:bold;">{hl}</span>', 1)
        P.append(f"<p>{body}</p>")
        if i.get("implication_ja"):
            P.append(f'<p><span style="color:{IMP_C};"><b>▶ 意味合い:</b> {esc(i["implication_ja"])}</span></p>')
        pub = f" / {esc(i['published'])}" if i.get("published") else ""
        P.append(f'<p><span style="color:#666666; font-size:12px;">出典: {esc(i.get("source",""))}({tag}{pub}) &nbsp;<a href="{esc(i["url"])}">記事を開く</a></span></p>')
        if n != len(items) - 1:
            P.append("<p>&nbsp;</p>")
    if data.get("note"):
        P.append(f'<p><span style="color:#666666; font-size:12px;">※ {esc(data["note"])}</span></p>')
    return "\n".join(P)



def post_to_self_chat(html, verify_text):
    """週報の投稿関数を流用するが、タブ選択だけ差し替える。
    ボットブラウザにはTeamsタブが複数あり(2026-10-27)、週報の関数は最初のタブを使うため
    別チャンネル表示のタブに当たって失敗する。自分宛チャット表示中のタブを優先する。"""
    import inspect
    sys.path.insert(0, str(Path.home() / "TeamsExport/scripts"))
    import weekly_ai_digest as w
    src = inspect.getsource(w.post_html_to_self_chat)
    old = 'page = next((pg for pg in ctx.pages\n                     if "teams.microsoft.com" in pg.url or "teams.cloud.microsoft" in pg.url), None)'
    new = ('_c = [pg for pg in ctx.pages if "teams.microsoft.com" in pg.url or "teams.cloud.microsoft" in pg.url]\n'
           '        page = next((pg for pg in _c if "あなた" in pg.title()), _c[0] if _c else None)')
    assert old in src, "weekly_ai_digestの構造が変わった"
    ns = dict(w.__dict__)
    exec(src.replace(old, new), ns)
    ns["post_html_to_self_chat"](html, verify_text)


CHANNEL_URL = ("https://teams.microsoft.com/_#/l/channel/19%3Ad5b28c13989b440dad18b999923f84f6%40thread.tacv2/"
               "05_%E9%96%A2%E9%80%A3%E6%83%85%E5%A0%B1%E5%85%B1%E6%9C%89"
               "?groupId=951a0954-c2dc-4738-9c12-fdb1abc47fdb&tenantId=fccbe2bf-88de-49c4-af92-1e9500cb29a4")
MENTION_TYPE = "@ベオグラード"      # 候補の先頭に「🇷🇸ベオグラード万博 行催事(制作)(Team)」が出る
MENTION_PICK = "行催事"
BOT_CDP = "http://127.0.0.1:9226"


def post_to_channel(html, verify_text):
    """🇷🇸ベオグラード万博 行催事(制作) / 関連情報共有 に、チームへの@メンション付きで新規投稿する。
    ブラウザ(共有ボットブラウザ)のTeams Web版で行い、デスクトップアプリは起動しない。
    URLは _#/l/channel 形式(teams.microsoft.com/l/... だとアプリ起動ページで止まる)。"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.connect_over_cdp(BOT_CDP)
        ctx = b.contexts[0]
        pg = new_tab(ctx)
        def _dlg(d):  # beforeunload等のダイアログ。二重処理でドライバが落ちるのを防ぐ
            try: d.accept()
            except Exception: pass
        pg.on("dialog", _dlg)
        try:
            pg.goto(CHANNEL_URL, timeout=60000)
            box = pg.locator("[data-tid=ckeditor]").first
            box.wait_for(timeout=90000)
            if not re.search(r"\d\d_関連情報共有", pg.title()):
                raise RuntimeError(f"チャンネルに着地できていない: {pg.title()!r}")
            pg.wait_for_timeout(3000)
            box.click()
            pg.keyboard.press("Meta+A"); pg.keyboard.press("Backspace")  # 下書きはタブをまたいで残る
            pg.wait_for_timeout(500)
            pg.keyboard.type(MENTION_TYPE, delay=150)
            opt = pg.locator('[data-tid^="autocomplete-picker-item-"]').filter(has_text=MENTION_PICK).filter(has_text=re.compile("Team|チーム")).first
            opt.wait_for(timeout=20000)
            opt.click()
            pg.wait_for_timeout(500)
            pg.keyboard.press("Shift+Enter")
            # OSのクリップボード/Meta+Vは使わない(ユーザーが別ブラウザ操作中だとそちらに貼り付くため)。
            # 対象ページ内でpasteイベントを合成し、このタブのエディタにだけ流し込む
            pasted = pg.evaluate("""(html) => {
                const el = document.querySelector('[data-tid=ckeditor]'); el.focus();
                const dt = new DataTransfer();
                dt.setData('text/html', html); dt.setData('text/plain', html.replace(/<[^>]+>/g, ''));
                return el.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""", html)
            pg.wait_for_timeout(2000)
            draft = box.inner_html()
            if "schema.skype.com/Mention" not in draft and 'itemtype' not in draft:
                raise RuntimeError("メンションが下書きに入っていない。送信を中止")
            if verify_text not in box.inner_text():
                raise RuntimeError("本文の貼り付けに失敗。送信を中止")
            if os.environ.get("EXPO_DRY"):  # 動作確認用: 送信せず下書きを消して終了
                print("DRY: draft ok, mention ok, len", len(box.inner_text()))
                pg.keyboard.press("Meta+A"); pg.keyboard.press("Backspace")
                return
            sent = pg.evaluate("() => { const b = document.querySelector('[data-tid=\"sendMessageCommands-send\"]');"
                               " if (!b || b.disabled) return false; b.click(); return true; }")
            if not sent:
                pg.keyboard.press("Enter")
            # 2026-11-19: 画面に本文が見えるだけでは実投稿を保証できない(送信中のまま保留された未送信メッセージも
            # 再読込後に残る)。状態アイコンが「送信済み」になったものだけを成功とみなす。
            def _confirmed():
                return pg.evaluate("""(t) => [...document.querySelectorAll('[data-tid="chat-pane-message"]')].slice(-3).some(m => {
                    if (!(m.innerText || '').includes(t)) return false;
                    const ic = document.getElementById('read-status-icon-' + m.dataset.mid);
                    const lab = ic ? (ic.getAttribute('aria-label') || '') : '';
                    return /送信済み|既読|Sent|Seen|Delivered/.test(lab) && !/送信中|Sending|失敗|Failed/.test(lab) && String(m.dataset.mid).length <= 14;
                })""", verify_text)
            for _ in range(40):
                pg.wait_for_timeout(1000)
                if _confirmed():
                    pg.wait_for_timeout(3000)
                    # 2026-11-26: 同じタブの再読込+6秒後の1回確認は誤判定したため、別タブで開き直して繰り返し確認する
                    status = _status(ctx, verify_text, 60)
                    if status == "sent":
                        return
                    raise RuntimeError(f"送信直後は送信済みだったが開き直して確認できない({status})")
            raise RuntimeError(f"投稿が送信済みにならない(送信中のまま/送信エラーの可能性) looked for {verify_text!r}")
        finally:
            pg.close()


PENDING = HERE / "pending.json"  # 送信を始めたが成功を記録できていない投稿(2026-11-26)


def _status(ctx, heading, wait_sec=30):
    """チャンネルを新しいタブで開き直し、headingの投稿の状態を返す: sent / stuck(送信中・失敗) / none。
    画面が読み込めないときは例外(=分からないので投稿し直さない)。"""
    pg = new_tab(ctx)
    pg.on("dialog", lambda d: None)
    try:
        for attempt in (1, 2):
            try:
                pg.goto(CHANNEL_URL, timeout=60000)
                pg.locator("[data-tid=chat-pane-message]").first.wait_for(timeout=90000)
                break
            except Exception:
                if attempt == 2:
                    raise
        if not re.search(r"\d\d_関連情報共有", pg.title()):
            raise RuntimeError(f"チャンネルに着地できていない: {pg.title()!r}")
        result = "none"
        for _ in range(wait_sec // 2):
            pg.wait_for_timeout(2000)
            labels = pg.evaluate("""(t) => [...document.querySelectorAll('[data-tid="chat-pane-message"]')]
                .filter(m => (m.innerText || '').includes(t)).map(m => {
                    const ic = document.getElementById('read-status-icon-' + m.dataset.mid);
                    const lab = ic ? (ic.getAttribute('aria-label') || '') : '';
                    return /送信中|Sending|失敗|Failed/.test(lab) || String(m.dataset.mid).length > 14 ? 'stuck' : 'sent'; })""", heading)
            if "sent" in labels:
                return "sent"
            if labels:
                result = "stuck"
        return result
    finally:
        pg.close()


def channel_status(heading):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        return _status(p.chromium.connect_over_cdp(BOT_CDP).contexts[0], heading)


def resolve_pending(now):
    """前回の送信が実際には届いていたかを確認する。戻り値: None=通常どおり収集へ / 0,1=ここで終了。"""
    if not PENDING.exists():
        return None
    pend = json.loads(PENDING.read_text())
    is_today = pend["date"] == f"{now:%Y-%m-%d}"
    try:
        status = channel_status(pend["heading"])
    except Exception as e:
        notify("INFO" if now.hour < 20 else "ERROR", JOB, "前回投稿の確認に失敗", detail=repr(e)[:400], log=str(LOG))
        return 1
    if status == "sent":
        st = load_state()
        st["seen"] = pend["seen"]
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1))
        PENDING.unlink()
        if is_today:
            notify("OK", JOB, "投稿済みを確認", detail="前回の送信がチャンネルに届いていたため、再投稿していません")
            return 0
        return None
    if status == "stuck" and is_today:
        notify("INFO" if now.hour < 20 else "ERROR", JOB, "投稿が送信中のまま", detail="二重投稿を避けるため再投稿していません。関連情報共有を確認してください")
        return 1
    PENDING.unlink()
    return None


def main():
    LOG.mkdir(exist_ok=True)
    now = datetime.now(JST)
    today = f"{now:%Y-%m-%d}"
    if not os.environ.get("EXPO_DRY"):
        rc = resolve_pending(now)
        if rc is not None:
            return rc
    st = load_state()
    seen = st["seen"][-150:]
    try:
        days = 7 if st["seen"] else 90  # 初回のみ遡及
        out = run_claude(PROMPT.format(today=today, days=days, seen="\n".join(seen) or "(なし)"))
        (LOG / f"{now:%Y%m%d_%H%M}.raw.txt").write_text(out)
        data = parse(out)
    except Exception as e:
        if now.hour >= 20: notify("ERROR", JOB, "収集に失敗", detail=str(e), log=str(LOG))
        return 1

    try:
        jitems, jerrs = collect_jetro()
        if jerrs: notify("INFO", JOB, "JETRO調達情報の一部取得に失敗", detail="; ".join(jerrs)[:500], log=str(LOG))
    except Exception as e:
        jitems = []; notify("INFO", JOB, "JETRO調達情報の取得に失敗", detail=repr(e), log=str(LOG))
    for fn in (collect_mofa, collect_meti):
        try:
            gi, ge = fn()
            jitems += gi
            if ge: notify("INFO", JOB, f"{fn.__name__}の一部取得に失敗", detail="; ".join(ge)[:500], log=str(LOG))
        except Exception as e:
            notify("INFO", JOB, f"{fn.__name__}に失敗", detail=repr(e)[:300], log=str(LOG))
    data["items"] = list(data.get("items", [])) + jitems
    items = [i for i in data["items"] if i.get("url") and i.get("key", i["url"]) not in seen]
    items.sort(key=lambda i: (not i.get("official"), i.get("category", "")))

    # レポート(Dropbox)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    rp = REPORT_DIR / f"expo_watch_{now:%Y%m%d}.md"
    L = [f"# ベオグラード万博 日次レポート {today}", ""]
    if data.get("note"):
        L += [f"> {data['note']}", ""]
    if not items:
        L.append("新着なし。")
    for i in items:
        tag = "【公式】" if i.get("official") else "【報道】"
        L += [f"## {tag}[{i.get('category','')}] {i.get('headline_ja','')}",
              f"{i.get('summary_ja','')}", f"▶ 意味合い: {i.get('implication_ja','')}", "",
              f"- 出典: {i.get('source','')} ({i.get('published','')}) / {i.get('lang','')}",
              f"- {i['url']}", ""]
    rp.write_text("\n".join(L))

    new_seen = (seen + [i.get("key", i["url"]) for i in items])[-300:]

    # Teams: チャンネルへ直接投稿(2026-10-27〜)。新着なしのときは投稿せず、自分宛Webhookにだけ報告
    def save_state():  # 投稿成功後にだけ既報URLを確定(失敗時の再試行で新着が消えないように)
        st["seen"] = new_seen
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1))

    if not items:
        save_state()
        notify("INFO", JOB, "更新なし", detail=data.get("note", ""), log=str(rp))
        return 0
    heading = f"今日の要点 ({today})"
    html = render_html(items, data, heading, len(seen) == 0, rp)
    if not os.environ.get("EXPO_DRY"):  # 送信前に控えを残す(確認に失敗しても次回は再投稿せず確認から)
        PENDING.write_text(json.dumps({"date": today, "heading": heading, "seen": new_seen}, ensure_ascii=False))
    try:
        post_to_channel(html, heading)
    except Exception as e:
        notify("INFO" if now.hour < 20 else "ERROR", JOB, "チャンネル投稿に失敗(再試行します)" if now.hour < 20 else "チャンネル投稿に失敗", detail=repr(e)[:400], log=str(rp))
        return 1
    if os.environ.get("EXPO_DRY"):  # DRYでは既報URLを確定させない
        return 0
    save_state()
    PENDING.unlink(missing_ok=True)
    notify("OK", JOB, f"投稿しました {len(items)}件", log=str(rp))
    return 0


if __name__ == "__main__":
    sys.exit(main())
