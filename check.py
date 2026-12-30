from audit import *
from statistics import mean,median
from math import isfinite
def profiles(i,clean=False):
    a=download(i)
    counts=collections.Counter()
    for k in a.namelist():
        if not k.lower().endswith('.xlsx'):continue
        with zipfile.ZipFile(io.BytesIO(a.read(k))) as inner:
            content=b' '.join(inner.read(f).lower() for f in inner.namelist() if f=='xl/sharedStrings.xml' or f.startswith('xl/worksheets/sheet'))
            if clean and not i and any(v in content for v in (b'ireland',b'cork')):
                counts['excluded_location']+=1
                continue
            for label in (b'duffy',b'amaliahaven',b'rotterdam'):
                if label in content:counts[label.decode()]+=1
        w=load_workbook(io.BytesIO(a.read(k)),read_only=True,data_only=True)
        sheet='Database' if i else 'Data'
        if sheet not in w.sheetnames:continue
        rows=w[sheet].iter_rows(values_only=True)
        h=[next(rows) for _ in range(3 if i else 6)]
        norm=lambda x: ''.join(str(x).lower().split())
        header=[norm(v) for v in h[-1]]
        dirrow=[norm(v) for v in h[1 if i else 3]]
        try:
            d=dirrow.index('loadingdirection' if i else 'loaddirection')
            q=header.index('qt(kn)' if i else 'q(kn)',d)
            s=q+(3 if i else 1)
            if header[s]!=('wt(mm)' if i else 's(mm)') or (not i and (q-d!=4 or norm(h[3][q])!='load-displacement')):raise ValueError()
        except (ValueError,IndexError):
            counts['schema_skip']+=1
            continue
        counts['sheets']+=1
        p=None
        if not i:
            try: key=[norm(v) for v in h[2]].index('id')
            except ValueError:
                counts['missing_id_header']+=1
                continue
        else:key=63
        old=None
        for row in rows:
            if row[d] is not None and (row[key] is None or norm(row[key])==old) and p and isinstance(row[q],(int,float)) and row[q]>p[-1][0] and norm(row[d]) in ('c','compression'):
                counts['continued']+=1
            elif row[d] is not None:
                if p:yield p
                p=None
                old=norm(row[key])
                if norm(row[d]) in ('c','compression'):
                    counts['compression_markers']+=1
                    p=[]
            if p is None:continue
            if not all(isinstance(row[c],(float,int)) and isfinite(row[c]) for c in (q,s)) or (p and row[q]<=p[-1][0]):
                if p:yield p
                p=None
                continue
            p.append((row[q],row[s]))
        if p:yield p
    print('schema',i,counts)
def harmonic(u,v,a,b):
    if u*v<=0:return 0
    return 3*(a+b)/((2*b+a)/u+(b+2*a)/v)
def test(p,j):
    (x0,y0),(x1,y1),(x,y),(x2,y2),(x3,y3)=p[j-2:j+3]
    a,b=x-x1,x2-x
    A,C=x1-x0,x3-x2
    l,m,r=(y1-y0)/A,(y2-y1)/(a+b),(y3-y2)/C
    e=y1+m*a-y
    left,right=a*(m-l),b*(r-m)
    ok=0<=l<=m<=r
    t=a/(a+b)
    pc=e+(a+b)*t*(1-t)*((1-t)*(harmonic(l,m,A,a+b)-m)-t*(harmonic(m,r,a+b,C)-m))
    # lower envelope from both exterior lines; extrapolation amplifies ordinate error
    slack=max(0,-e/2,(e-left)/(2+2*a/A),(e-right)/(2+2*b/C))
    return e,pc,ok,min(left,right),slack
assert test([(x,x*x) for x in range(5)],2)[4]==0
assert test([(0,0),(1,1),(2,3.5),(3,5),(4,8)],2)[4]>0
for i in (range(2) if __name__=='__main__' else []):
    curves=list(profiles(i))
    by=[[test(p,j) for j in range(2,len(p)-2)] for p in curves if len(p)>=5]
    ev=[v for g in by for v in g]
    elig=[v for v in ev if v[2]]
    print('segments eligible_length windows compatible covered negative beyond',len(curves),len(by),len(ev),len(elig),sum(v[4]<1e-8 for v in elig),sum(v[0]<-1e-8 for v in elig),sum(v[0]>v[3]+1e-8 for v in elig))
    print('equal curve MAE linear PCHIP',*[round(mean(mean(abs(v[z]) for v in g) for g in by),5) for z in (0,1)])
    print('curves with compatible windows; equal curve coverage',sum(any(v[2] for v in g) for g in by),mean(mean(v[4]<1e-8 for v in g if v[2]) for g in by if any(v[2] for v in g)))
    print('scenario counts at 0.05 0.1 0.2 mm on compatible subset',*[sum(v[4]<=u for v in elig) for u in (.05,.1,.2)])
    print('median nominal width',median(v[3] for v in elig))
    print('PCHIP lower MAE count',sum(sum(abs(v[1]) for v in g)<sum(abs(v[0]) for v in g) for g in by))
    print('medians of per-segment MAE',*[median(mean(abs(v[z]) for v in g) for g in by) for z in (0,1)])
