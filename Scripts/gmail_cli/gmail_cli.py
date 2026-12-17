#!/usr/bin/env python3
"""個人Gmail(maxakisan@gmail.com)をIMAPで読む/下書きを作るCLI(送信はしない)。ブラウザ不要。
アプリパスワードはmacOSキーチェーン(service=gmail-imap-app, account=ADDR)に保存して使う。

  gmail_cli.py search "Gmail検索式" [--limit 10]   例: "newer_than:7d from:yukisaito312@gmail.com"
  gmail_cli.py read UID                            本文(text/plain優先)と添付名を表示
  gmail_cli.py recent [--days 3] [--limit 20]      直近の受信(プロモ/ソーシャル除外)
  gmail_cli.py attach UID [--out DIR]              添付を保存(既定 ~/Downloads/gmail_attach_UID)
  gmail_cli.py draft --body-file F [--to A] [--subject S] [--reply-uid UID] [--attach F ...]
        下書きを作る(送信はしない)。--reply-uid で返信スレッドに入る(宛先・件名・In-Reply-To自動)。
検索は [Gmail]/All Mail 対象。UID は search の出力に出る。
"""
import imaplib, email, sys, subprocess, re, argparse, html, os, time, mimetypes
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from email.header import decode_header, make_header
from email.utils import parsedate_to_datetime

ADDR = "maxakisan@gmail.com"


def password():
    r = subprocess.run(["security", "find-generic-password", "-a", ADDR, "-s", "gmail-imap-app", "-w"],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit("キーチェーンにアプリパスワードがありません。README参照(security add-generic-password -a %s -s gmail-imap-app -w)" % ADDR)
    return r.stdout.strip().replace(" ", "")


def connect():
    m = imaplib.IMAP4_SSL("imap.gmail.com")
    m._encoding = "utf-8"  # 日本語の検索語を送るため
    m.login(ADDR, password())
    # 「すべてのメール」は言語で名前が変わる/似た名前の別フォルダがあるので、\All 属性で探す
    name = next(re.search(r'"/" (.+)$', l.decode()).group(1) for l in m.list()[1] if b"\\All" in l)
    m.select(name, readonly=True)
    return m


def dh(v):
    return str(make_header(decode_header(v or "")))


def uids(m, q):
    m.literal = q.encode("utf-8")  # 日本語はリテラルで送る(引用符内の生UTF-8はGmailが拒否)
    typ, d = m.uid("SEARCH", "CHARSET", "UTF-8", "X-GM-RAW")
    return d[0].split()


def hdr(m, u):
    typ, d = m.uid("FETCH", u, "(BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])")
    msg = email.message_from_bytes(d[0][1])
    try:
        dt = parsedate_to_datetime(msg["Date"]).astimezone().strftime("%Y-%m-%d %H:%M")
    except Exception:
        dt = msg["Date"] or ""
    return dt, dh(msg["From"]), dh(msg["Subject"])


def search(q, limit):
    m = connect()
    for u in uids(m, q)[::-1][:limit]:
        dt, f, s = hdr(m, u)
        print(f"{u.decode()}\t{dt}\t{f}\t{s}")


def body_of(msg):
    plain = htm = None
    atts = []
    for p in msg.walk():
        if p.get_content_maintype() == "multipart":
            continue
        fn = p.get_filename()
        if fn:
            atts.append(dh(fn)); continue
        ct = p.get_content_type()
        try:
            t = p.get_payload(decode=True).decode(p.get_content_charset() or "utf-8", "replace")
        except Exception:
            continue
        if ct == "text/plain" and plain is None: plain = t
        elif ct == "text/html" and htm is None: htm = t
    if plain is None and htm:
        plain = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"(?s)<(style|script).*?</\1>|<br\s*/?>|</p>", "\n", htm)))
    return plain or "", atts


def read(uid):
    m = connect()
    typ, d = m.uid("FETCH", uid.encode(), "(BODY.PEEK[])")
    msg = email.message_from_bytes(d[0][1])
    b, atts = body_of(msg)
    print("From:", dh(msg["From"]), "\nDate:", msg["Date"], "\nSubject:", dh(msg["Subject"]))
    if atts: print("添付:", ", ".join(atts))
    print("\n" + b)


def attach(uid, out):
    m = connect()
    typ, d = m.uid("FETCH", uid.encode(), "(BODY.PEEK[])")
    msg = email.message_from_bytes(d[0][1])
    out = out or os.path.expanduser("~/Downloads/gmail_attach_" + uid)
    os.makedirs(out, exist_ok=True)
    n = 0
    for p in msg.walk():
        fn = p.get_filename()
        if not fn: continue
        path = os.path.join(out, os.path.basename(dh(fn)))
        open(path, "wb").write(p.get_payload(decode=True)); print(path); n += 1
    if not n: print("添付なし")


def draft(a):
    body = open(a.body_file, encoding="utf-8").read()
    msg = EmailMessage()
    msg["From"] = ADDR
    to, subj = a.to, a.subject
    if a.reply_uid:
        m = connect()
        typ, d = m.uid("FETCH", a.reply_uid.encode(), "(BODY.PEEK[HEADER])")
        o = email.message_from_bytes(d[0][1])
        to = to or dh(o["Reply-To"] or o["From"])
        subj = subj or ("Re: " + re.sub(r"^(re:\s*)+", "", dh(o["Subject"]), flags=re.I))
        mid = o["Message-ID"]
        if mid:
            msg["In-Reply-To"] = mid
            msg["References"] = ((o["References"] or "") + " " + mid).strip()
    if not (to and subj):
        sys.exit("--to と --subject が必要です(--reply-uid なしの場合)")
    msg["To"], msg["Subject"], msg["Date"], msg["Message-ID"] = to, subj, formatdate(localtime=True), make_msgid()
    if a.cc: msg["Cc"] = a.cc
    msg.set_content(body)
    for f in a.attach or []:
        ct = mimetypes.guess_type(f)[0] or "application/octet-stream"
        mt, st = ct.split("/")
        msg.add_attachment(open(f, "rb").read(), maintype=mt, subtype=st, filename=os.path.basename(f))
    m = imaplib.IMAP4_SSL("imap.gmail.com"); m.login(ADDR, password())
    name = next(re.search(r'"/" (.+)$', l.decode()).group(1) for l in m.list()[1] if b"\\Drafts" in l)
    typ, r = m.append(name, "\\Draft", imaplib.Time2Internaldate(time.time()), msg.as_bytes())
    print(typ, "下書きを作成:", name, "| To:", to, "| Subject:", subj)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("arg", nargs="?")
    ap.add_argument("--limit", type=int, default=15); ap.add_argument("--days", type=int, default=3)
    ap.add_argument("--out"); ap.add_argument("--to"); ap.add_argument("--cc"); ap.add_argument("--subject")
    ap.add_argument("--body-file"); ap.add_argument("--reply-uid"); ap.add_argument("--attach", action="append")
    a = ap.parse_args()
    if a.cmd == "search": search(a.arg, a.limit)
    elif a.cmd == "read": read(a.arg)
    elif a.cmd == "recent": search(f"newer_than:{a.days}d -category:promotions -category:social -from:info", a.limit)
    elif a.cmd == "attach": attach(a.arg, a.out)
    elif a.cmd == "draft": draft(a)
    else: sys.exit(__doc__)
