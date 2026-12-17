#!/usr/bin/env python3
"""ラズパイ用: 全件突合(full_match.json)で「本当に未アップ」と判定した B/D を、NAS各ボリュームからAmazon Photosへ送る。
- 送り先: クラウド Photos/<トップ(年など)>/<NASのサブパス>(NASの Photo_xxx/<top>/... の <top> 以降をそのまま再現)。
- 再開可能: 完了分は ~/.local/state/amazon_photos/backlog_done.json に記録。cron から繰り返し起動しても多重起動しない(flock)。
- .lrdata と Lightroom は対象外。cookie切れは停止+Teams通知(ログイン後の次回起動で自動再開)。--dry-run で件数のみ。
"""
import os, sys, json, time, fcntl, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raspi_upload as R
import subprocess
def _curl(args, timeout):  # 応答に不正なバイトが混ざっても落ちない
    p = subprocess.run(['curl', '-s', '--max-time', str(timeout), '-w', '\n%{http_code}'] + args, capture_output=True)
    body, _, code = p.stdout.decode('utf-8', 'replace').rpartition('\n'); return int(code or 0), body
R.curl = _curl
NAS = '/srv/nas'; DRY = '--dry-run' in sys.argv
MATCH = os.path.join(R.STATE, 'full_match.json'); DONE = os.path.join(R.STATE, 'backlog_done.json'); LOGF = os.path.join(R.STATE, 'backlog.log')
def log(*a):
    l = datetime.datetime.now().strftime('%m-%d %H:%M:%S ') + ' '.join(map(str, a)); print(l, flush=True); open(LOGF, 'a', encoding='utf-8').write(l + '\n')
ORDER = ['Photo_2024-2026/2026', 'Photo_-2019/2018', 'Photo_-2019/2019']
def prio(rel):
    t = '/'.join(rel.split('/')[:2]); return (ORDER.index(t) if t in ORDER else len(ORDER), rel)
cache = {}
def kids(node):
    if node not in cache: cache[node] = R.children(node)
    return cache[node]
def folder_for(parts):  # parts = [top, sub1, ...]
    node = R.PHOTOS_CLOUD
    for p in parts:
        files, folders = kids(node)
        if p not in folders:
            folders[p] = R.ensure_folder(node, p, folders)
        node = folders[p]
    return node
def main():
    lock = open(os.path.join(R.STATE, 'backlog.lock'), 'w')
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: print('別プロセスが実行中'); return
    rows = [x for x in json.load(open(MATCH))['rows'] if x[2] in 'BD' and '.lrdata' not in x[0] and x[0].split('/')[1] != 'Lightroom']
    done = set(json.load(open(DONE))) if os.path.exists(DONE) else set()
    todo = sorted([x for x in rows if x[0] not in done], key=lambda x: prio(x[0]))
    tb = sum(x[1] for x in todo)
    log(f'=== 開始 対象{len(rows)}件 / 残り{len(todo)}件 {tb/1e9:.1f}GB', '(dry-run)' if DRY else '')
    if DRY: return
    st = dict(ok=0, dup=0, fail=0, skip=0); t0 = time.time(); sent = 0
    try:
        for rel, sz, v, _ in todo:
            vol, *parts = rel.split('/'); path = f'{NAS}/{vol}/Photos/' + '/'.join(parts)
            if not os.path.exists(path): st['skip'] += 1; log('  無い', path); continue
            node = folder_for(parts[:-1]); name = parts[-1]
            if name in kids(node)[0]: done.add(rel); st['skip'] += 1; continue
            t = time.time(); r = R.upload(path, node)
            if r in ('ok', 'dup'): st[r] += 1; done.add(rel); kids(node)[0].add(name); sent += sz
            else: st['fail'] += 1
            log(f'  {r} {rel[-60:]} {sz/1e6:.1f}MB {time.time()-t:.1f}s  累計ok{st["ok"]} 残{len(todo)-st["ok"]-st["dup"]-st["skip"]-st["fail"]}')
            if (st['ok'] + st['dup']) % 20 == 0: json.dump(sorted(done), open(DONE, 'w'), ensure_ascii=False)
            if st['fail'] >= 30: raise RuntimeError('失敗が30件に達したため停止')
    except R.AuthError as e:
        json.dump(sorted(done), open(DONE, 'w'), ensure_ascii=False); log('!!! cookie切れ', e); R.notify_auth(str(e)); sys.exit(2)
    except Exception as e:
        json.dump(sorted(done), open(DONE, 'w'), ensure_ascii=False); log('!!! エラー', repr(e)); R.notify('[ERROR] Photos未アップ分: 停止', f'未アップ分の送信が止まりました。\n詳細: {e!r}\n成功{st["ok"]}件。ログ: ~/.local/state/amazon_photos/backlog.log'); sys.exit(1)
    json.dump(sorted(done), open(DONE, 'w'), ensure_ascii=False); log('=== 完了', st)
    if st['ok'] + st['dup'] + st['fail']:
        R.notify(('[DONE]' if not st['fail'] else '[WARN]') + f' Photos未アップ分: 完了 {st["ok"]}件', f'未アップ分の送信が終わりました。成功{st["ok"]} / 重複{st["dup"]} / 失敗{st["fail"]} / スキップ{st["skip"]}。所要{int((time.time()-t0)//60)}分。')
main()
