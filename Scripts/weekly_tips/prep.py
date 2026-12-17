#!/usr/bin/env python3
"""週次AI Tipsのアンバサダー向け投稿を、送信直前まで準備する(会社Mac・9226のTeams)。
usage: prep.py [YYYY-MM-DD(その週の月曜)] [--no-teams] [--note 補足文だけ]
"""
import json, sys, os, zipfile, subprocess, datetime, copy
from pathlib import Path
H = Path(__file__).resolve().parent
S = json.load(open(H/'schedule.json'))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
today = datetime.date.today()
mon = datetime.date.fromisoformat(args[0]) if args else today - datetime.timedelta(days=today.weekday())
key = mon.isoformat()
W = S['weeks'].get(key)
if not W: sys.exit(f'NO_SCHEDULE {key}: この週のTips予定がschedule.jsonにありません(新しい月分の資料が必要)')
nxt = S['weeks'].get((mon+datetime.timedelta(days=7)).isoformat())
out = Path(S['out_root'])/f'週次配信_{mon:%Y%m%d}'; out.mkdir(parents=True, exist_ok=True)

# 1) その週のスライドだけのpptx
from pptx import Presentation
keep = {n for t in W['tips'] for n in t['slides']}
prs = Presentation(S['deck'])
ids = prs.slides._sldIdLst
for i, sid in reversed(list(enumerate(list(ids), 1))):
    if i not in keep:
        prs.part.drop_rel(sid.rId); ids.remove(sid)
ext = prs.part._element.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}extLst')
if ext is not None:  # セクション削除(電通テンプレ規約)
    for e in list(ext):
        if b'sectionLst' in __import__('lxml.etree', fromlist=['x']).tostring(e): ext.remove(e)
nums = '_'.join(str(t['no']) for t in W['tips'])
pptx = out/f'AI_Tips12月_{W["label"].replace("/","-")}_Tips{nums}_{mon:%Y%m%d}.pptx'
prs.save(pptx)

# 2) その週のデモ素材zip
zp = out/f'デモ素材_{W["label"].replace("/","-")}_{mon:%Y%m%d}.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for t in W['tips']:
        d = Path(S['demo_root'])/t['demo']
        for f in d.rglob('*'):
            if f.is_file() and not f.name.startswith('.'): z.write(f, Path(t['demo'])/f.relative_to(d))

# 3) 文面
lines = ['皆様','お疲れさまです。今週('+W['label']+')の部会でご紹介いただきたいTipsは、下記の'+('2つ' if len(W['tips'])==2 else '1つ')+'です。','',
         '■今週のTips']
for t in W['tips']: lines.append(f'Tips{t["no"]}　{t["title"]}(デモ素材:{t["demo"]})')
lines += ['','資料の各Tipsの次のページに実演動画があります。今週分の資料とデモ素材を添付します。']
if nxt: lines += ['', '来週('+nxt['label']+')は、'+'、'.join(f'Tips{t["no"]}「{t["title"]}」' for t in nxt['tips'])+'です。']
text = '\n'.join(lines)
(out/'投稿文面.md').write_text(text, encoding='utf-8')
print('OUT', out); print(text)

st = json.load(open(H/'state.json')); st['prepared'][key] = datetime.datetime.now().isoformat(timespec='minutes')
json.dump(st, open(H/'state.json','w'), ensure_ascii=False, indent=1)
if '--no-teams' in sys.argv: sys.exit()
r = subprocess.run(['node', str(H/'teams_draft.js'), S['chat'], str(out/'投稿文面.md'), str(pptx), str(zp)], cwd=os.path.expanduser('~/.local/share/claude-playwright'))
sys.exit(r.returncode)
