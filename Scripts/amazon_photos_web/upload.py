#!/usr/bin/env python3
"""NAS上のイベントフォルダを、Amazon Photos(web, gmailブラウザ=CDP 9227)のクラウド Photos/2026/<イベント> へ
サブフォルダごとアップロードする。再実行で未アップロード分だけ補完(クラウド側のファイル名で照合)。
使い方: python3 -I upload.py <イベントフォルダ名> [...]   ログ: ~/amazon_photos_web_upload.log
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "browser_common")); from newtab import new_tab, new_tab_async
import os, re, sys, time, json
from playwright.sync_api import sync_playwright

ROOT = next((r for r in [os.path.expanduser('~/nas_rw/Photos/2026'), '/Volumes/Photo_2026-/Photos/2026'] if os.path.isdir(r)), os.path.expanduser('~/nas_rw/Photos/2026'))
CLOUD_2026 = 'https://www.amazon.co.jp/photos/folders/UecYh1TFRrCeJo-kvCln6Q'
ACCEPT = set('.avif .bmp .gif .heic .heif .jpg .jpeg .jxl .ora .png .svg .tif .tiff .webp .dng .ari .bay .cr2 .cr3 .crw .erf .gpr .3fr .fff .dc2 .dcr .dcs .drf .k25 .kdc .mos .pxn .mef .mdc .mrw .nef .nrw .orf .pef .ptx .cap .eip .iiq .raf .raw .rw2 .rwl .rwz .r3d .srw .x3f .cs1 .arw .sr2 .srf .3g2 .3gp .asf .avi .f4p .f4v .flv .mkv .m4v .mov .mp4 .mpg .mpeg .mts .ogg .ogv .qt .swf .webm .wmv'.split())
BATCH_N, BATCH_BYTES = 80, 6e9
LOG = os.path.expanduser('~/amazon_photos_web_upload.log')

def log(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(s, flush=True); open(LOG, 'a').write(s + '\n')

DATE = re.compile(r'^\d{4}年\d{1,2}月\d{1,2}日$')
def body(p): return p.evaluate('document.body.innerText')

def listing(p):
    """フォルダページに出ている項目名を、スクロールしながら集める"""
    names = set(); last = -1
    for _ in range(60):
        lines = body(p).split('\n')
        for i in range(1, len(lines)):
            if DATE.match(lines[i].strip()): names.add(lines[i-1].strip())
        if len(names) == last: break
        last = len(names)
        p.mouse.move(700, 500); p.mouse.wheel(0, 3000); p.wait_for_timeout(700)
    p.evaluate('window.scrollTo(0,0)')
    return names

def header_count(p, name):
    """フォルダ名の次の行にある項目数(ファイル+サブフォルダ)。一覧は仮想スクロールで過小に数えるので、完了判定に使う"""
    L = [x.strip() for x in body(p).split('\n')]
    for i in range(len(L) - 1):
        if L[i] == name and L[i+1].isdigit(): return int(L[i+1])
    return None

def folder_links(p):
    return p.evaluate("""[...document.querySelectorAll('a[href*="/photos/folders/"]')].map(a=>[a.innerText.trim().split('\\n')[0],a.href])""")

def ensure_folder(p, parent_url, name):
    p.goto(parent_url); p.wait_for_timeout(5000)
    seen = None
    for _ in range(80):
        for t, h in folder_links(p):
            if t == name and h.rstrip('/') != parent_url.rstrip('/'): return h
        n = len(folder_links(p))
        if n == seen: break
        seen = n; p.mouse.move(700, 500); p.mouse.wheel(0, 4000); p.wait_for_timeout(600)
    p.goto(parent_url); p.wait_for_timeout(4000)
    p.get_by_role('button', name='フォルダーを作成する').click(); p.wait_for_timeout(1000)
    i = p.locator('input[placeholder*="フォルダ名"]'); i.click(); i.press_sequentially(name, delay=15)
    p.get_by_test_id('dialog-button-create-folder').click(); p.wait_for_timeout(5000)
    log('フォルダ作成', name, p.url)
    return p.url

def upload_batch(b, p, files):
    cdp = b.contexts[0].new_cdp_session(p); ev = []
    cdp.on('Page.fileChooserOpened', lambda e: ev.append(e))
    cdp.send('Page.enable'); cdp.send('Page.setInterceptFileChooserDialog', {'enabled': True})
    try:
        empty = p.get_by_text('写真を追加する')
        if empty.count() and '空です' in body(p):
            empty.first.click()
        else:
            p.get_by_role('button', name='追加').first.click(); p.wait_for_timeout(600)
            p.locator('button.upload-files-link').click(); p.wait_for_timeout(1000)
            p.get_by_text('このフォルダーにアップロードして追加').first.click()
        for _ in range(20):
            if ev: break
            p.wait_for_timeout(500)
        if not ev: raise RuntimeError('file chooser not opened')
        cdp.send('DOM.setFileInputFiles', {'files': files, 'backendNodeId': ev[0]['backendNodeId']})
        started = False; t0 = time.time(); lastprog = (None, time.time())
        while True:
            t = body(p); m = re.search(r'(\d+)個のうち(\d+)個', t)
            if m:
                started = True
                if m.group(2) != lastprog[0]: lastprog = (m.group(2), time.time())
                elif time.time() - lastprog[1] > 900: raise RuntimeError('progress stalled 15min')
            elif (started or time.time() - t0 > 120) and re.search(r'個の項目をアップロードしました|失敗|エラー', t): break
            elif started and not m: break
            elif time.time() - t0 > 300 and not started: raise RuntimeError('upload never started')
            p.wait_for_timeout(4000)
        msg = re.findall(r'[^\n]*(?:アップロードしました|失敗|エラー)[^\n]*', body(p))
        log('  結果表示:', msg[:3])
    finally:
        try: cdp.send('Page.setInterceptFileChooserDialog', {'enabled': False})
        except Exception: pass
        cdp.detach()

def sync_dir(b, p, local, cloud_url):
    ents = sorted(os.listdir(local))
    files = [e for e in ents if os.path.isfile(os.path.join(local, e)) and not e.startswith('._')]
    ok = [f for f in files if os.path.splitext(f)[1].lower() in ACCEPT]
    skipped = [f for f in files if f not in ok]
    if skipped: log('  対象外(形式):', len(skipped), skipped[:5])
    for attempt in range(3):
        p.goto(cloud_url); p.wait_for_timeout(5000)
        have = listing(p)
        todo = [f for f in ok if f not in have]
        hc = header_count(p, os.path.basename(local))
        nsub = len([e for e in ents if os.path.isdir(os.path.join(local, e)) and not e.startswith(('.', '$'))])
        if todo and hc is not None and hc - nsub >= len(ok):
            log(f'  ヘッダ件数{hc}(サブフォルダ{nsub})>=ローカル{len(ok)}: 一覧の数え漏れとみなし完了扱い'); todo = []
        log(f'{os.path.basename(local)}: ローカル{len(ok)} クラウド済{len(ok)-len(todo)} 未{len(todo)} (試行{attempt+1})')
        if not todo: break
        batch, size = [], 0
        for f in todo:
            fp = os.path.join(local, f); sz = os.path.getsize(fp)
            if batch and (len(batch) >= BATCH_N or size + sz > BATCH_BYTES):
                yield_upload(b, p, cloud_url, batch); batch, size = [], 0
            batch.append(os.path.join(local, f)); size += sz
        if batch: yield_upload(b, p, cloud_url, batch)
    else:
        p.goto(cloud_url); p.wait_for_timeout(5000)
        miss = [f for f in ok if f not in listing(p)]
        if miss: log('  !! 未アップロード残:', len(miss), miss[:5])
    for d in [e for e in ents if os.path.isdir(os.path.join(local, e)) and not e.startswith(('.', '$'))]:
        url = ensure_folder(p, cloud_url, d)
        sync_dir(b, p, os.path.join(local, d), url)

def yield_upload(b, p, cloud_url, batch):
    p.goto(cloud_url); p.wait_for_timeout(4000)
    log('  アップロード開始', len(batch), '件', round(sum(os.path.getsize(x) for x in batch)/1e9, 2), 'GB')
    try: upload_batch(b, p, batch)
    except Exception as e: log('  !! batch error', repr(e)[:200])

def main(events):
    with sync_playwright() as pw:
        b = pw.chromium.connect_over_cdp('http://localhost:9227')
        p = new_tab(b.contexts[0])
        try:
            for ev in events:
                log('=== 開始', ev)
                url = ensure_folder(p, CLOUD_2026, ev)
                sync_dir(b, p, os.path.join(ROOT, ev), url)
                log('=== 完了', ev)
        finally:
            p.close()

if __name__ == '__main__':
    names = []
    for a in sys.argv[1:]:
        if a.startswith('#'):
            ds = sorted(d for d in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, d)))
            names.append([d for d in ds if d.startswith(a[1:9])][int(a[9:] or 0)])
        else:
            names += [x for x in os.listdir(ROOT) if x.startswith(a)]
    main(names)
