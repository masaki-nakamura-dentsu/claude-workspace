#!/usr/bin/env python3
"""SessionStart hook: 会社Mac(d14461)で、その週のAI Tipsアンバサダー向け投稿が未完了なら、Claudeに準備を指示する。"""
import json, os, datetime, getpass, sys
from pathlib import Path
if getpass.getuser() != 'd14461': sys.exit()
H = Path(__file__).resolve().parent
t = datetime.date.today()
if t.weekday() > 4: sys.exit()
mon = t - datetime.timedelta(days=t.weekday()); key = mon.isoformat()
st = json.load(open(H/'state.json')); S = json.load(open(H/'schedule.json'))
if key in st['posted']: sys.exit()
# 自動判定: Teams exportに今週の中村の共有会投稿(Tips言及)があれば投稿済み
try:
    ex = Path.home()/'TeamsExport/data/teams_messages.jsonl'
    for l in open(ex):
        r = json.loads(l)
        if '共有会' in (r['chat'] or '') and r['author'] and '中村' in r['author'] and (r['date'] or '') >= key and 'Tips' in (r['text'] or ''):
            st['posted'].append(key); json.dump(st, open(H/'state.json','w'), ensure_ascii=False, indent=1); sys.exit()
except Exception: pass
prep = st['prepared'].get(key)
if key not in S['weeks']:
    msg = f'【AI Tips週次配信】今週({key}週)のTips予定が schedule.json にありません。新しい月分の資料を確認し、最初にユーザーへ一言伝えてください。'
elif prep:
    msg = f'【AI Tips週次配信】今週分は {prep} に下書き(Teams入力欄・添付付き)を準備済みで、送信確認が未了です。最初にユーザーへ「今週のAI Tipsは送信済みですか?」と聞き、送信済みなら state.json の posted に {key} を追加してください(未送信なら「送って」で send.js)。'
else:
    wd = '月曜' if t.weekday()==0 else '今週(月曜に準備されなかったため遅れ)'
    msg = f'【AI Tips週次配信・最優先】{wd}です。ユーザーの依頼を始める前に、`python3 "{H}/prep.py"` を実行して、今週のアンバサダー向け投稿(文面+その週のスライド+デモ素材zip)をTeams「GBC AI業務活用PJ 共有会」の入力欄に送信直前まで作り、ユーザーに「下書き完了、送信してください(「送って」で私が送信可)」と最初に伝えてください。送信はユーザーの確認後のみ。'
print(json.dumps({"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":msg}}, ensure_ascii=False))
