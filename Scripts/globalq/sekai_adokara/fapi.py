import json,subprocess
E_='Default-fccbe2bf-88de-49c4-af92-1e9500cb29a4'
BASE=f"https://api.flow.microsoft.com/providers/Microsoft.ProcessSimple/environments/{E_}"
def call(method,path,body=None):
    tok=open('/private/tmp/claude-503/s/501155534597/scratchpad/tok.txt').read().strip()
    sep='&' if '?' in path else '?'
    cmd=['curl','-s','-w','\n%{http_code}','-X',method,f"{BASE}{path}{sep}api-version=2016-11-01",'-H',f'Authorization: {tok}','-H','Content-Type: application/json']
    if body is not None: cmd+=['--data-binary','@-']
    r=subprocess.run(cmd,input=json.dumps(body) if body is not None else None,capture_output=True,text=True)
    out,code=r.stdout.rsplit('\n',1)
    try: j=json.loads(out) if out.strip() else {}
    except: j={'raw':out[:800]}
    return int(code),j
