import re
def norm(t):
    L=[l.strip().replace('\xa0','').strip() for l in t.replace('\r','').split('\n')]
    L=[l for l in L if l and not l.startswith('[http') and not re.fullmatch(r'\S+\+\d+',l)]
    out=[]
    for i,l in enumerate(L):
        if i>0 and (re.match(r'\d+\. ',l) or l.startswith('今日の総括') or i==1): out.append('')
        out.append(l)
    return '\n'.join(out)
