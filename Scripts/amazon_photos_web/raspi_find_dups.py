#!/usr/bin/env python3
"""重複扱い(dup_seen.json)のNASファイルが、クラウドのどのフォルダにあるかを名前+サイズで探して集計する。"""
import os, sys, json
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raspi_upload as r
cache = {}
def path_of(nid):
    if nid in cache: return cache[nid]
    c, d = r.drive('GET', f'nodes/{nid}', {})
    nm = d.get('name') or '?'; par = (d.get('parents') or [None])[0]
    cache[nid] = (path_of(par) + '/' + nm) if par and d.get('kind') == 'FOLDER' and par != nid and nm else nm
    return cache[nid]
res = defaultdict(Counter)
for rel, size in sorted(r.DUPS.items()):
    ev, name = rel.split('/')[0], os.path.basename(rel)
    c, d = r.drive('GET', 'nodes', dict(filters=f'name:{name}', asset='ALL', limit=50))
    hits = [x for x in d.get('data', []) if x.get('status') == 'AVAILABLE' and x.get('contentProperties', {}).get('size') == size]
    if not hits: res[ev]['(同サイズが見つからず)'] += 1; continue
    for h in hits[:1]: res[ev][path_of(h['parents'][0])] += 1
out = {ev: dict(c.most_common()) for ev, c in res.items()}
json.dump(out, open(os.path.join(r.STATE, 'dup_locations.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
