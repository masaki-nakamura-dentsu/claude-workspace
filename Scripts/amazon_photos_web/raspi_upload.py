#!/usr/bin/env python3
"""ラズパイ常駐用: NAS(Photo_2026-)の画像を Amazon Photos(photos/2026/<イベント>/...)へ直接アップロードする。
- 画像ファイルのみ(動画は送らない)。クラウド側のファイル名で未アップ分だけ送る(再実行しても重複しない)。
- 認証: ~/.config/amazon_photos/cookie.txt(upload用) と cookie_drive.txt(フォルダ作成/一覧用)。Mac側 raspi_cookie_refresh.py で更新。
- cookie切れ(401/403)は status.json に auth_error を書いて停止。TEAMS_WEBHOOK_URL が環境にあれば Teams にも通知。
使い方: python3 raspi_upload.py [イベント名の先頭 ...]   (引数なし=全イベント)  --dry-run で送らず一覧のみ
"""
import os, sys, json, time, fcntl, hashlib, subprocess, urllib.parse, datetime

BASE = '/srv/nas/Photo_2026-/Photos'   # 構造: BASE/<西暦>/<イベント>/(サブフォルダ)/画像
MIN_YEAR = 2026                        # この年以降の <西暦> フォルダを自動で対象にする(2027年以降は作るだけで対象になる)
PHOTOS_CLOUD = 'bIK9CopsSsSWirOqFzR9YQ'  # クラウド Photos/ 直下(ここに <西暦> フォルダが並ぶ)
ROOT = BASE + '/2026'                  # 互換用(重複記録のキー基準)
CLOUD_2026 = 'UecYh1TFRrCeJo-kvCln6Q'
APPID = 'YW16bjEuYXBwbGljYXRpb24uMjllMmU2YjgxZDE3NDhjYWIxZjM4MDQwZGZmMjJkYmY'
CONF = os.path.expanduser('~/.config/amazon_photos')
STATE = os.path.expanduser('~/.local/state/amazon_photos')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'
# 画像のみ(動画拡張子は含めない)
IMG_EXT = set('.avif .bmp .gif .heic .heif .jpg .jpeg .jxl .png .svg .tif .tiff .webp .dng .ari .bay .cr2 .cr3 .crw .erf .gpr .3fr .fff .dc2 .dcr .dcs .drf .k25 .kdc .mos .pxn .mef .mdc .mrw .nef .nrw .orf .pef .ptx .cap .eip .iiq .raf .raw .rw2 .rwl .rwz .r3d .srw .x3f .cs1 .arw .sr2 .srf'.split())
MIN_AGE_SEC = 300  # 書き込み中のファイルを避ける
DRY = '--dry-run' in sys.argv

os.makedirs(STATE, exist_ok=True)
LOG = os.path.join(STATE, 'upload.log')

def log(*a):
    line = datetime.datetime.now().strftime('%m-%d %H:%M:%S ') + ' '.join(str(x) for x in a)
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f: f.write(line + '\n')

def status(**kw):
    p = os.path.join(STATE, 'status.json')
    try: d = json.load(open(p))
    except Exception: d = {}
    d.update(kw, updated=datetime.datetime.now().isoformat(timespec='seconds'))
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)

class AuthError(Exception): pass

def cookie(name): return open(os.path.join(CONF, name)).read().strip()

def curl(args, timeout):
    r = subprocess.run(['curl', '-s', '--max-time', str(timeout), '-w', '\n%{http_code}'] + args, capture_output=True, text=True)
    body, _, code = r.stdout.rpartition('\n')
    return int(code or 0), body

def drive(method, path, params=None, data=None):
    ck = cookie('cookie_drive.txt')
    sid = next((c.split('=', 1)[1] for c in ck.split('; ') if c.startswith('session-id=')), '')
    hdr = ['-H', 'x-amzn-sessionid: ' + sid, '-H', 'Cookie: ' + ck, '-H', 'x-amz-clouddrive-appid: ' + APPID, '-H', 'x-requested-with: XMLHttpRequest',
           '-H', 'Content-Type: application/json', '-H', 'Origin: https://www.amazon.co.jp', '-H', 'Referer: https://www.amazon.co.jp/', '-H', 'User-Agent: ' + UA]
    url = 'https://www.amazon.co.jp/drive/v1/' + path
    q = dict(resourceVersion='V2', ContentType='JSON'); q.update(params or {})
    url += '?' + urllib.parse.urlencode(q)
    args = hdr + (['-X', 'POST', '-d', json.dumps(data)] if method == 'POST' else [])
    for i in range(4):
        code, body = curl(args + [url], 60)
        if code in (401, 403): raise AuthError(f'{code} {body[:120]}')
        if code in (200, 201, 409): return code, (json.loads(body) if body.strip().startswith('{') else {})
        time.sleep(3 * (i + 1))
    raise RuntimeError(f'drive {method} {path} 失敗 {code} {body[:150]}')

def rel_key(path):
    """重複記録(dup_seen.json)のキー。2026年分は従来どおり年フォルダからの相対パス、2027年以降は西暦から。"""
    r = os.path.relpath(path, BASE)
    return r[5:] if r.startswith('2026/') else r

def year_targets(create=False):
    """[(西暦, NASの年フォルダ, クラウドの年フォルダnode)]。create=Trueなら無い年フォルダをクラウドに作る。"""
    _, cloud = children(PHOTOS_CLOUD)
    out = []
    for y in sorted(d for d in os.listdir(BASE) if d.isdigit() and len(d) == 4 and int(d) >= MIN_YEAR and os.path.isdir(os.path.join(BASE, d))):
        p = os.path.join(BASE, y)
        if not has_images(p): continue
        out.append((y, p, ensure_folder(PHOTOS_CLOUD, y, cloud) if create else cloud.get(y)))
    return out

def children(node):
    files, folders, off = set(), {}, 0
    while True:
        _, d = drive('GET', f'nodes/{node}/children', dict(asset='ALL', limit=200, offset=off, sort="['kind DESC', 'name ASC']"))
        data = d.get('data', [])
        for x in data:
            if x.get('status') not in (None, 'AVAILABLE'): continue
            (folders.__setitem__(x['name'], x['id']) if x['kind'] == 'FOLDER' else files.add(x['name']))
        off += len(data)
        if not data or off >= d.get('count', 0): return files, folders

def ensure_folder(parent, name, known):
    if name in known: return known[name]
    code, d = drive('POST', 'nodes', data=dict(kind='FOLDER', name=name, parents=[parent], resourceVersion='V2', ContentType='JSON'))
    nid = d.get('id') or d.get('info', {}).get('nodeId')
    if not nid: raise RuntimeError(f'フォルダ作成失敗 {name} {d}')
    log('フォルダ作成' if code != 409 else 'フォルダ既存', name); return nid

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def upload(path, parent):
    size = os.path.getsize(path); name = os.path.basename(path); m = md5(path)
    url = 'https://upload-photos.amazon.co.jp/v2/upload?' + urllib.parse.urlencode(dict(conflictResolution='RENAME', fileSize=size, name=name, parentNodeId=parent))
    args = ['-X', 'POST', '-H', 'Cookie: ' + cookie('cookie.txt'), '-H', 'x-amz-clouddrive-appid: ' + APPID, '-H', 'x-amzn-file-md5: ' + m,
            '-H', 'Content-Type: application/x-www-form-urlencoded', '-H', 'Origin: https://www.amazon.co.jp', '-H', 'Referer: https://www.amazon.co.jp/',
            '-H', 'User-Agent: ' + UA, '--data-binary', '@' + path, url]
    for i in range(4):
        code, body = curl(args, max(120, size // 200_000))
        if code == 201: return 'ok'
        if code == 409: return 'dup'
        if code in (401, 403): raise AuthError(f'{code} {body[:120]}')
        log(f'  再試行{i+1} {name} http={code} {body[:100]}'); time.sleep(5 * (i + 1))
    return 'fail'

def has_images(d):
    for r, ds, fs in os.walk(d):
        ds[:] = [x for x in ds if not x.startswith(('.', '$'))]
        if any(os.path.splitext(f)[1].lower() in IMG_EXT and not f.startswith('.') for f in fs): return True
    return False

DUPF = os.path.join(STATE, 'dup_seen.json')
try: DUPS = json.load(open(DUPF))   # {NASの相対パス: サイズ} 重複(409)と判定済み。次回から送らない
except Exception: DUPS = {}

def sync_dir(local, node, stats):
    files, folders = children(node)
    for e in sorted(os.scandir(local), key=lambda e: e.name):
        n = e.name
        if n.startswith(('.', '$')): continue
        if e.is_dir():
            if has_images(e.path):
                sync_dir(e.path, ensure_folder(node, n, folders), stats)
        elif os.path.splitext(n)[1].lower() in IMG_EXT and n not in files:
            if time.time() - e.stat().st_mtime < MIN_AGE_SEC: stats['skip_new'] += 1; continue
            rel = rel_key(e.path)
            if DUPS.get(rel) == e.stat().st_size: continue  # 重複判定済み(同サイズ)
            if DRY: stats['todo'] += 1; log('  [dry] 未アップ', e.path); continue
            t = time.time(); r = upload(e.path, node); stats[r] += 1
            if r == 'dup': DUPS[rel] = e.stat().st_size; json.dump(DUPS, open(DUPF, 'w'), ensure_ascii=False)
            log(f'  {r} {n} {e.stat().st_size/1e6:.1f}MB {time.time()-t:.1f}s')
            status(last_upload=n, **{k: v for k, v in stats.items()})
            if r == 'fail': stats['fail'] += 0

def precount(local, node, ignore=frozenset()):
    """全体件数と未アップ件数を数える(フォルダは作らない)。node=None はクラウドに無いフォルダ。"""
    files, folders = children(node) if node else (set(), {})
    t = p = tb = pb = 0
    for e in os.scandir(local):
        n = e.name
        if n.startswith(('.', '$')): continue
        if e.is_dir():
            if has_images(e.path):
                a, b, c, d = precount(e.path, folders.get(n), ignore); t += a; p += b; tb += c; pb += d
        elif os.path.splitext(n)[1].lower() in IMG_EXT:
            sz = e.stat().st_size; t += 1; tb += sz
            if n not in files and n not in ignore and DUPS.get(rel_key(e.path)) != sz: p += 1; pb += sz
    return t, p, tb, pb

def notify(title, message):
    """Teams webhook へ {title,message} 形式で送る(cronは環境変数を引き継がないので ~/.zshenv から読む)。"""
    url = os.environ.get('TEAMS_WEBHOOK_URL')
    if not url:
        try:
            import re
            for l in open(os.path.expanduser('~/.zshenv'), encoding='utf-8'):
                m = re.match(r'\s*export\s+TEAMS_WEBHOOK_URL=["\']?([^"\'\s]+)', l)
                if m: url = m.group(1)
        except OSError: pass
    if not url or DRY: return
    body = json.dumps({'title': title, 'message': message}, ensure_ascii=False)
    subprocess.run(['curl', '-s', '-o', '/dev/null', '-X', 'POST', '-H', 'Content-Type: application/json; charset=utf-8', '--data-binary', body, url])

def notify_auth(msg):
    notify('[ERROR] Photos常駐: Amazon要ログイン', f'Amazonのログインが切れ、アップロードが止まっています。\n対処: 1) gmailブラウザでAmazon(amazon.co.jp)にログイン 2) 個人Macで raspi_cookie_refresh.py を実行(keep-alive稼働中なら30分以内に自動同期)\n詳細: {msg}')

def notify_done(stats, started, total):
    """今回の実行で1件でも送った/失敗したときだけ、完了を通知する(何も無い毎時実行では送らない)。"""
    if not (stats['ok'] or stats['fail']): return
    el = int((time.time() - started) // 60)
    if stats['fail']:
        notify(f"[WARN] Photos常駐: 完了(失敗{stats['fail']}件)", f"アップロードが終わりました(失敗あり)。\n今回: 成功{stats['ok']}件 / 重複{stats['dup']}件 / 失敗{stats['fail']}件\n所要: {el}分\n失敗分は次の毎時07分に再試行します。ログ: ~/.local/state/amazon_photos/upload.log")
    else:
        notify(f"[DONE] Photos常駐: 完了 {stats['ok']}件", f"アップロードがすべて終わりました。以降は新しいファイルが増えるまで動きません(毎時07分に確認)。\n今回: 成功{stats['ok']}件 / 重複{stats['dup']}件 / 失敗0件\n所要: {el}分\nクラウド全体: {total}件(未アップ0)")

def main():
    lock = open(os.path.join(STATE, 'lock'), 'w')
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: print('別プロセスが実行中'); return
    pre = [a for a in sys.argv[1:] if not a.startswith('--')]
    stats = dict(ok=0, dup=0, fail=0, todo=0, skip_new=0)
    t0 = time.time()
    status(state='running', error=None, started=datetime.datetime.now().isoformat(timespec='seconds'))
    try:
        targets = year_targets(create=not DRY)
        work = []  # (年フォルダのクラウドnode, イベント名, NASのパス)
        for y, yp, ynode in targets:
            cl = children(ynode)[1] if ynode else {}
            evs = sorted(d for d in os.listdir(yp) if os.path.isdir(os.path.join(yp, d)) and not d.startswith(('.', '$')) and has_images(os.path.join(yp, d)))
            if pre: evs = [d for d in evs if any(d.startswith(p) for p in pre)]
            work += [(ynode, ev, os.path.join(yp, ev), cl.get(ev)) for ev in evs]
        log('=== 開始', len(work), 'イベント', [y for y, _, _ in targets], '(dry-run)' if DRY else '')
        total = pending = 0
        for _, ev, path, cnode in work:
            a, b, _, _ = precount(path, cnode); total += a; pending += b
        status(total=total, pending_start=pending, remaining=pending)
        log('全体', total, '件 / 未アップ', pending, '件')
        for ynode, ev, path, cnode in work:
            if ynode is None: continue
            top = children(ynode)[1]
            sync_dir(path, ensure_folder(ynode, ev, top), stats)
        status(state='idle', remaining=max(0, pending - stats['ok'] - stats['dup']), **stats); log('=== 完了', stats); notify_done(stats, t0, total)
    except AuthError as e:
        status(state='auth_error', error=str(e)); log('!!! cookie切れ', e); notify_auth(str(e)); sys.exit(2)
    except Exception as e:
        status(state='error', error=str(e)); log('!!! エラー', repr(e)); notify('[ERROR] Photos常駐: アップ失敗', f'アップロード中にエラーで止まりました。\n詳細: {e!r}\nログ: ~/.local/state/amazon_photos/upload.log'); sys.exit(1)

if __name__ == '__main__':
    main()
