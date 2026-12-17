#!/usr/bin/env python3
"""SDカード → SSD → NAS 取り込み(重複スキップ・Teams進捗通知)。

使い方:
  sd_import.py scan                      # 新規ファイルを日付別に一覧(コピーしない)
  sd_import.py run 20261210=GBC昼夜局会   # 日付=内容名 を指定してコピー(複数可)
  既に SSD に YYYYMMDD で始まるフォルダがあれば内容名は省略可: run 20261210

重複判定: SSD/NAS の年フォルダ全体に「同名+同サイズ」があればスキップ。
流れ: SD→SSD(検証)→NAS。NASはAmazon Photosへ自動アップロード設定済み(Mac側からは進捗不可視)。
"""
import os, sys, shutil, time, subprocess, glob
from datetime import datetime

SD = '/Volumes/Untitled'
SSD = '/Volumes/Extreme SSD'
NAS = '/Volumes/Photo_2026-/Photos'
NOTIFY = os.path.expanduser('~/ICPTokyo2022 Dropbox/中村正樹/.claude-sync/Scripts/notify/teams_notify.py')
JOB = '写真取込'
INTERVAL = 300  # 秒ごとに進捗通知
MEDIA_DIRS = [os.path.join(SD, 'DCIM')]
SKIP = ('.',)


def notify(level, summary, detail=''):
    cmd = ['python3', NOTIFY, level, JOB, summary]
    if detail:
        cmd += ['--detail', detail]
    try:
        subprocess.run(cmd, timeout=60)
    except Exception as e:
        print('notify失敗', e)


def index(root):
    s = set()
    for r, _, fs in os.walk(root):
        for f in fs:
            if f.startswith('.'):
                continue
            try:
                s.add((f, os.path.getsize(os.path.join(r, f))))
            except OSError:
                pass
    return s


def sd_files():
    out = []
    for d in MEDIA_DIRS:
        for r, _, fs in os.walk(d):
            for f in fs:
                if f.startswith('.'):
                    continue
                p = os.path.join(r, f)
                st = os.stat(p)
                out.append((p, f, st.st_size, datetime.fromtimestamp(st.st_mtime).strftime('%Y%m%d')))
    return sorted(out, key=lambda x: x[1])


def new_by_date(year):
    known = index(os.path.join(SSD, year)) | index(os.path.join(NAS, year))
    by = {}
    for p, f, sz, d in sd_files():
        if (f, sz) in known:
            continue
        by.setdefault(d, []).append((p, f, sz))
    return by


def find_folder(root, date, name):
    year = date[:4]
    base = os.path.join(root, year)
    os.makedirs(base, exist_ok=True)
    if name:
        return os.path.join(base, date + name)
    hits = glob.glob(os.path.join(base, date + '*'))
    if hits:
        return hits[0]
    sys.exit(f'{date} のフォルダが無く内容名も未指定です')


def copy_all(items, dest, state):
    os.makedirs(dest, exist_ok=True)
    for p, f, sz in items:
        t = os.path.join(dest, f)
        if os.path.exists(t) and os.path.getsize(t) == sz:
            state['done'] += 1; state['bytes'] += sz
            continue
        shutil.copyfile(p, t + '.part')
        if os.path.getsize(t + '.part') != sz:
            raise RuntimeError(f'サイズ不一致 {f}')
        os.rename(t + '.part', t)
        state['done'] += 1; state['bytes'] += sz
        if time.time() - state['last'] >= INTERVAL:
            state['last'] = time.time()
            notify('INFO', f"{state['label']} {state['done']}/{state['total']}",
                   f"{state['bytes']/1e9:.1f}/{state['sum']/1e9:.1f}GB 経過{int((time.time()-state['t0'])/60)}分")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'scan'
    year = str(datetime.now().year)
    by = new_by_date(year)
    if cmd == 'scan':
        for d, it in sorted(by.items()):
            print(d, len(it), f'{sum(i[2] for i in it)/1e9:.1f}GB')
        return
    targets = {}
    for a in sys.argv[2:]:
        d, _, n = a.partition('=')
        targets[d] = n
    for d, n in targets.items():
        items = by.get(d, [])
        if not items:
            print(d, '新規なし'); continue
        ssd_dir = find_folder(SSD, d, n)
        nas_dir = os.path.join(NAS, d[:4], os.path.basename(ssd_dir))
        total = sum(i[2] for i in items)
        name = os.path.basename(ssd_dir)
        notify('INFO', f'開始 {len(items)}枚 {total/1e9:.0f}GB', f'{name}\nSD→SSD→NAS(重複除外済み)')
        for label, dest in (('SSD', ssd_dir), ('NAS', nas_dir)):
            st = dict(done=0, total=len(items), bytes=0, sum=total, last=time.time(), t0=time.time(), label=label)
            copy_all(items, dest, st)
            notify('INFO', f'{label}コピー完了 {len(items)}枚', name)
        notify('INFO', f'AmazonPhotos開始 {len(items)}枚', f'{name}\n{total/1e9:.1f}GB。NAS保存完了、ラズパイが10分以内にアップロード開始(進捗は毎時07分にラズパイから報告)')
        notify('DONE', f'{name[:8]} 取込完了', f'{len(items)}枚/{total/1e9:.1f}GB。SDカードは取り外し可')


if __name__ == '__main__':
    main()
