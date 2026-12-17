#!/usr/bin/env python3
"""個人Mac用: Amazon Photosのセッション維持(keep-alive)。launchd で30分ごとに実行。
- gmailブラウザ(CDP 9227)のcookie jarで Amazon を軽く叩く(タブは開かない=フォーカスを奪わない)。レスポンスで更新されたcookieはブラウザ側に保存される。
- cookieが前回ラズパイへ送った内容から変わっていたら、ラズパイ ~/.config/amazon_photos/ へ同期(値は出力しない)。
- ログアウト(401/サインインへ遷移)を検知したら、Teamsへ「Amazonのログインが必要」を通知(同じ状態は6時間に1回まで)。ログインし直せば次回実行で自動復旧・同期。
使い方: python3 -I raspi_keepalive.py   (--no-notify で通知なし)
"""
import os, sys, json, time, hashlib, subprocess, tempfile
from playwright.sync_api import sync_playwright

APPID = 'YW16bjEuYXBwbGljYXRpb24uMjllMmU2YjgxZDE3NDhjYWIxZjM4MDQwZGZmMjJkYmY'
ROOT_NODE = 'UecYh1TFRrCeJo-kvCln6Q'
T = {'cookie.txt': 'https://upload-photos.amazon.co.jp/v2/upload', 'cookie_drive.txt': 'https://www.amazon.co.jp/drive/v1/nodes'}
STATE = os.path.expanduser('~/.local/state/amazon_photos_keepalive.json')
NOTIFY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notify', 'teams_notify.py')
LOG = os.path.expanduser('~/Library/Logs/amazon_photos_keepalive.log')
RENOTIFY_SEC = 6 * 3600

def log(*a):
    line = time.strftime('%m-%d %H:%M:%S ') + ' '.join(map(str, a))
    print(line, flush=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, 'a', encoding='utf-8').write(line + '\n')

def load():
    try: return json.load(open(STATE))
    except Exception: return {}

def save(d): json.dump(d, open(STATE, 'w'))

def notify(level, summary, detail):
    if '--no-notify' in sys.argv: return
    subprocess.run([sys.executable, '-I', NOTIFY, level, 'Photos常駐', summary, '--detail', detail], check=False)

def main():
    st = load()
    with sync_playwright() as pw:
        b = pw.chromium.connect_over_cdp('http://localhost:9227'); c = b.contexts[0]
        sid = next((x['value'] for x in c.cookies(['https://www.amazon.co.jp/']) if x['name'] == 'session-id'), '')
        hdr = {'x-amzn-sessionid': sid, 'x-amz-clouddrive-appid': APPID, 'x-requested-with': 'XMLHttpRequest'}
        r = c.request.get(f'https://www.amazon.co.jp/drive/v1/nodes/{ROOT_NODE}?resourceVersion=V2&ContentType=JSON', headers=hdr)
        ok = r.status == 200
        if ok:  # ページ側も軽く叩いて、ブラウザ側のセッション(cookie更新)も延長する
            p = c.request.get('https://www.amazon.co.jp/photos/all', max_redirects=0, headers={'accept': 'text/html'})
            if 300 <= p.status < 400 and 'signin' in (p.headers.get('location') or ''): ok = False
        cks = {n: '; '.join(f"{x['name']}={x['value']}" for x in c.cookies([u])) for n, u in T.items()}
    if not ok:
        log('NG ログアウト/401', r.status)
        if time.time() - st.get('ng_notified', 0) > RENOTIFY_SEC:
            notify('WARN', 'Amazonのログインが必要', 'gmailブラウザのAmazon(amazon.co.jp)がログアウトしています。ログインし直してください(次回の自動確認でcookieをラズパイへ同期、アップロードは毎時07分に再開)。')
            st['ng_notified'] = time.time()
        st['ok'] = False; save(st); sys.exit(2)
    VOL = ('csm-hit=', 'cwr_s=', 'cwr_u=')  # 毎回変わる計測cookieは変化判定から除く
    h = hashlib.sha256(json.dumps({n: sorted(x for x in s.split('; ') if not x.startswith(VOL)) for n, s in cks.items()}, sort_keys=True).encode()).hexdigest()
    if h != st.get('hash') or not st.get('ok', True):
        with tempfile.TemporaryDirectory() as td:
            for n, s in cks.items():
                fp = os.path.join(td, n); open(fp, 'w').write(s); os.chmod(fp, 0o600)
                subprocess.run(['scp', '-q', fp, f'raspi:.config/amazon_photos/{n}'], check=True)
        subprocess.run(['ssh', 'raspi', 'chmod 600 ~/.config/amazon_photos/*.txt; python3 - <<E\nimport json,os;p=os.path.expanduser("~/.local/state/amazon_photos/status.json");d=json.load(open(p));d["state"]="idle" if d.get("state")=="auth_error" else d.get("state");json.dump(d,open(p,"w"))\nE'], check=True)
        log('OK cookieをラズパイへ同期')
        if st.get('ok') is False:
            notify('INFO', 'Amazonログイン復旧', 'ログインを確認し、cookieをラズパイへ同期しました。アップロードは毎時07分に再開します。')
    else: log('OK 変化なし')
    st.update(hash=h, ok=True, ng_notified=0); save(st)

if __name__ == '__main__': main()
