#!/usr/bin/env python3
"""ラズパイ用: 毎時07分(cron)に Amazon Photos アップロードの進捗を Teams へ報告する。
- アップロード中(state=running で進行あり) → [INFO] 1時間に1回「完了/全体」
- 未アップがあるのに止まっている(running だが更新30分以上なし/プロセス無し、error、失敗残り) → [WARN]
- 何もすることが無い(idle で残り無し) → 報告しない。auth_error は raspi_upload.py 側で通知済みなので報告しない。
"""
import os, re, json, time, subprocess, datetime
STATE = os.path.expanduser('~/.local/state/amazon_photos')

def webhook():
    url = os.environ.get('TEAMS_WEBHOOK_URL')
    if not url:
        try:
            for l in open(os.path.expanduser('~/.zshenv'), encoding='utf-8'):
                m = re.match(r'\s*export\s+TEAMS_WEBHOOK_URL=["\']?([^"\'\s]+)', l)
                if m: url = m.group(1)
        except OSError: pass
    return url

def send(title, message):
    url = webhook()
    if not url: return
    body = json.dumps({'title': title, 'message': message}, ensure_ascii=False)
    subprocess.run(['curl', '-s', '-o', '/dev/null', '-X', 'POST', '-H', 'Content-Type: application/json; charset=utf-8', '--data-binary', body, url])

def fmt_eta(sec):
    m = int(sec // 60)
    return f'約{m}分' if m < 90 else f'約{m/60:.1f}時間'

def main():
    time.sleep(45)  # 同時刻起動の raspi_upload.py の開始を待つ
    st = json.load(open(os.path.join(STATE, 'status.json')))
    state = st.get('state'); ok = st.get('ok', 0); dup = st.get('dup', 0); fail = st.get('fail', 0); skip = st.get('skip_new', 0)
    age = (datetime.datetime.now() - datetime.datetime.fromisoformat(st['updated'])).total_seconds()
    alive = subprocess.run(['pgrep', '-f', 'raspi_upload.py'], capture_output=True).returncode == 0
    if state == 'auth_error': return  # raspi_upload.py 側で通知済み
    # 全体/残りはクラウドの実態から毎回数える(実行の途中でも正確)
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import raspi_upload as ru
    evstat = []
    try:  # 重複(409)扱いでクラウドのフォルダに現れないファイルは、残りに数えない
        ignore = {m.group(1) for l in open(os.path.join(STATE, 'upload.log'), encoding='utf-8') for m in [re.match(r'.{15}  dup (\S+) ', l)] if m}
    except OSError: ignore = set()
    try:
        total = pending = tbytes = pbytes = 0
        evpath = {}
        for y, yp, ynode in ru.year_targets():
            top = ru.children(ynode)[1] if ynode else {}
            for ev in sorted(os.listdir(yp)):
                d = os.path.join(yp, ev)
                if os.path.isdir(d) and not ev.startswith(('.', '$')) and ru.has_images(d):
                    a, b, c, dd = ru.precount(d, top.get(ev), ignore); total += a; pending += b; tbytes += c; pbytes += dd
                    label = ev if y == '2026' else f'{y}/{ev}'; evpath[label] = d
                    evstat.append((label, a, b, dd))
    except Exception as e:
        send('[WARN] Photos常駐: 進捗の集計失敗', f'{e!r}'[:300]); return
    done = total - pending; dbytes = tbytes - pbytes
    now = time.time(); sp = os.path.join(STATE, 'report_state.json')
    try: prev = json.load(open(sp))
    except Exception: prev = None
    json.dump({'t': now, 'done': done, 'dbytes': dbytes}, open(sp, 'w'))
    hour_delta = rate = None  # rate = バイト/秒
    if prev and now - prev['t'] > 600 and 'dbytes' in prev:
        hour_delta = done - prev['done']; rate = (dbytes - prev['dbytes']) / (now - prev['t'])
    if not rate or rate <= 0:  # 前回報告が無い場合は現在の実行のログから(送信MB合計/経過時間)
        try:
            ls = open(os.path.join(STATE, 'upload.log'), encoding='utf-8').read().splitlines()
            i = max(k for k, l in enumerate(ls) if '=== 開始' in l)
            rows = [(l[:14], float(re.search(r' ([\d.]+)MB ', l).group(1))) for l in ls[i:] if re.match(r'.{15}  ok ', l)]
            fmt = lambda t: datetime.datetime.strptime('2026-' + t.strip(), '%Y-%m-%d %H:%M:%S')
            el = (fmt(rows[-1][0]) - fmt(rows[0][0])).total_seconds()
            rate = sum(m for _, m in rows[1:]) * 1e6 / el if el > 0 else None
        except Exception: rate = None
    pct = done / total * 100 if total else 100
    gb = lambda x: f'{x/1e9:.1f}GB'
    prog = f'{done:,}/{total:,}件({pct:.0f}%)'
    eta = f'残り{fmt_eta(pbytes / rate).replace("約","")}' if rate and pending else ''
    last = st.get('last_upload'); lastev = None
    if state == 'running' and last:
        for ev, *_ in evstat:
            if any(last in fs for _, _, fs in os.walk(evpath[ev])): lastev = ev; break
    cur = next(((e, a, b, dd) for e, a, b, dd in evstat if e == lastev), None) or next(((e, a, b, dd) for e, a, b, dd in evstat if b > 0), None)
    lines = [f'進捗: {done:,} / {total:,} 件 = {pct:.1f}%', f'(残り {pending:,} 件・{gb(pbytes)} / 全体 {gb(tbytes)})']
    if cur:
        lines += ['', 'アップロード中: ', f'　{cur[0]}', f'　(このフォルダ {cur[1]:,}件中 残り {cur[2]:,}件・{gb(cur[3])})']
        rest = [f'・{e}({b:,}件)' for e, a, b, dd in evstat if b > 0 and e != cur[0]]
        if rest: lines += ['', 'アップロード待ち: '] + [r + ('、' if i < len(rest) - 1 else '') for i, r in enumerate(rest)]
    if eta: lines += ['', f'完了見込み: {eta}', f'(残りデータ量 {gb(pbytes)} ÷ 直近の速度 {rate/1e6:.1f}MB/秒で計算)']
    if hour_delta is not None: lines.append(f'この1時間で +{hour_delta:,} 件')
    lines += ['', f'参考: 現在の実行は {st["started"][5:16].replace("T"," ")} 開始、その累計で送信 {ok:,}・重複 {dup}・失敗 {fail}',
              f'最後にアップ: {st.get("last_upload")}(更新 {st["updated"][11:16]})']
    detail = '\n'.join(lines)
    if pending == 0: return
    if state == 'running':
        if age > 1800 or not alive:
            send(f'[WARN] Photos常駐: 停止疑い {pct:.0f}%', detail + '\n更新が30分以上ない、またはプロセスが無い。upload.log を確認。')
        else:
            send(f'[INFO] Photos常駐: {pct:.0f}% ' + (eta if eta else f'{done}/{total}'), detail)
    elif state == 'error':
        send(f'[WARN] Photos常駐: 異常停止 {pct:.0f}%', detail + f'\nエラー: {st.get("error")}')
    elif state == 'idle' and pending > skip:
        send(f'[WARN] Photos常駐: 未完了 {pct:.0f}%', detail + '\n未アップが残ったまま待機中。次の毎時実行で再試行される。')

if __name__ == '__main__':
    main()
