#!/usr/bin/env python3
"""ラズパイ用(読み取り専用): NAS全ボリューム(Photo_*/Photos/<フォルダ>)とAmazon Photos(Photos/<同名フォルダ>)を突き合わせ、未アップの画像を一覧にする。
アップロード・フォルダ作成は一切しない。名前+フォルダ位置で判定(raspi_upload.py と同じ基準)。
出力: ~/.local/state/amazon_photos/crawl_check.log(進捗) / crawl_result.json(結果) 。 使い方: nohup python3 raspi_crawl_check.py &
"""
import os, sys, json, time, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raspi_upload as R
PHOTOS_CLOUD = 'bIK9CopsSsSWirOqFzR9YQ'
NAS = '/srv/nas'
OUT = os.path.join(R.STATE, 'crawl_result.json'); LOGF = os.path.join(R.STATE, 'crawl_check.log')
def log(*a):
    l = datetime.datetime.now().strftime('%m-%d %H:%M:%S ') + ' '.join(map(str, a)); print(l, flush=True); open(LOGF, 'a', encoding='utf-8').write(l + '\n')

def walk(local, node, rel, missing, cnt):
    files, folders = R.children(node) if node else (set(), {})
    try: ents = sorted(os.scandir(local), key=lambda e: e.name)
    except OSError as e: log('  読めない', local, e); return
    for e in ents:
        n = e.name
        if n.startswith(('.', '$')): continue
        try:
            if e.is_dir():
                if R.has_images(e.path): walk(e.path, folders.get(n), rel + '/' + n, missing, cnt)
            elif os.path.splitext(n)[1].lower() in R.IMG_EXT:
                sz = e.stat().st_size; cnt['total'] += 1; cnt['bytes'] += sz
                if n not in files: cnt['pending'] += 1; cnt['pbytes'] += sz; missing.append([rel + '/' + n, sz])
        except OSError as ex: log('  読めない', e.path, ex)
    time.sleep(0.03)

def main():
    _, cloud = R.children(PHOTOS_CLOUD)
    res = {'started': datetime.datetime.now().isoformat(timespec='seconds'), 'tops': [], 'missing': []}
    vols = sorted(v for v in os.listdir(NAS) if v.startswith('Photo_') and os.path.isdir(f'{NAS}/{v}/Photos'))
    log('=== クロール開始', vols)
    for v in vols:
        base = f'{NAS}/{v}/Photos'
        for top in sorted(os.listdir(base)):
            p = os.path.join(base, top)
            if not os.path.isdir(p) or top.startswith(('.', '$')) or not R.has_images(p): continue
            if v == 'Photo_2026-' and top == '2026':  # 常駐アップ側と同じ基準で全イベントを数える
                pass
            missing, cnt = [], dict(total=0, bytes=0, pending=0, pbytes=0)
            walk(p, cloud.get(top), f'{v}/{top}', missing, cnt)
            row = dict(volume=v, top=top, cloud_folder=top in cloud, **cnt); res['tops'].append(row); res['missing'] += missing
            log(f"{v}/{top}: 全{cnt['total']}件 未アップ{cnt['pending']}件 ({cnt['pbytes']/1e9:.1f}GB) クラウド側フォルダ{'あり' if top in cloud else 'なし'}")
            json.dump(res, open(OUT, 'w'), ensure_ascii=False)
    res['finished'] = datetime.datetime.now().isoformat(timespec='seconds'); json.dump(res, open(OUT, 'w'), ensure_ascii=False)
    log('=== クロール完了 未アップ合計', len(res['missing']), '件')
try: main()
except R.AuthError as e: log('!!! cookie切れ', e); sys.exit(2)
