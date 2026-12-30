from audit import *
from statistics import median,mean
from math import isfinite
def metric(p):
    rows=[]
    for j in range(2,len(p)-2):
        (x0,y0),(x1,y1),(x,y),(x2,y2),(x3,y3)=p[j-2:j+3]
        a,b=x-x1,x2-x
        l,m,r=(y1-y0)/(x1-x0),(y2-y1)/(a+b),(y3-y2)/(x3-x2)
        e=y1+m*a-y
        B=min(a*(m-l),b*(r-m))
        eligible=0<=l<=m<=r
        rows.append((e,B,eligible))
    return rows
def study(i):
    a=download(i)
    files=[k for k in a.namelist() if k.lower().endswith('.xlsx')]
    seen=collections.Counter()
    tests=[]
    for k in files:
        w=load_workbook(io.BytesIO(a.read(k)),read_only=True,data_only=True)
        if ('Database' if i else 'Data') not in w.sheetnames:continue
        t=w['Database' if i else 'Data']
        dr,q,s=(65,67,70) if i else (126,130,131)
        rows=t.iter_rows(max_col=s+1,values_only=True)
        header=[next(rows) for _ in range(3 if i else 6)]
        h=tuple(str(r[q])+' '+str(r[s]) for r in header)
        seen[h]+=1
        if not any(('Load' in v or 'kN' in v) for v in h): continue
        p=None
        for r in rows:
            if r[dr]!=None:
                tag=str(r[dr]).strip().lower()
                seen[tag]+=1
                p=[]
                tests.append((tag,p))
            if p is None: continue
            if not all(isinstance(r[c],(int,float)) and isfinite(r[c]) for c in (q,s)):
                if p:p=None
                continue
            if p and r[q]<=p[-1][0]:
                p=None
                continue
            p.append((r[q],r[s]))
    print('schema',seen.most_common(12),flush=True)
    for tag,n in collections.Counter(t for t,p in tests).most_common(4):
        valid=[p for t,p in tests if t==tag and len(p)>=5]
        print('direction',tag,n,len(valid),sum(p[-1][1]>p[0][1] for p in valid))
        if not valid:continue
        by=[metric(p) for p in valid]
        allrows=sum(by,[])
        use=[(e,b) for e,b,ok in allrows if ok]
        print('windows',len(allrows),'eligible',len(use),'covered',sum(-1e-8<=e<=b+1e-8 for e,b in use),'pileMAE',mean(mean(abs(e) for e,b,ok in group) for group in by))
for i in range(2):study(i)
