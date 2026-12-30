from cork import *
from math import isfinite
from score import key
def curves(seen):
    stat=collections.Counter()
    res=[]
    for site,t in enumerate(cork(),1):
        H=list(t.values)
        if site==19:continue
        for j,row in enumerate(H):
            for c,x in enumerate(row):
                if str(x).strip()!='Load (kN)':continue
                if site==32 and c!=0:continue
                if site==8 and c in (4,12):continue
                s=c+(2 if site==8 else 1)
                assert 'mm' in row[s]
                p=[]
                for r in H[j+1:]:
                    if not all(isinstance(r[i],(float,int)) and isfinite(r[i]) for i in (c,s)):
                        if p:break
                        continue
                    if p and r[c]<=p[-1][0]:break
                    p.append((r[c],r[s]))
                stat['pairs']+=1
                if len(p)<5:
                    stat['short']+=1
                    continue
                if p[-1][1]<p[0][1]:
                    stat['negative orientation']+=1
                    p=[(a,-b) for a,b in p]
                if key(p) in seen:
                    stat['duplicate']+=1
                    continue
                seen.add(key(p))
                res.append((site,p))
    print('selection',stat,collections.Counter(s for s,p in res))
    return res
if __name__=='__main__':
    curves(set())
    with zipfile.ZipFile('/tmp/ireland.zip') as z:
        b=next(z.read(k) for k in z.namelist() if k.endswith('AI.xlsx'))
        assert hashlib.sha256(b).hexdigest()=='9bc595181f481e35c4f757125d434c2f7cb2e9e45e66574a3e32e5c7939b4491'
        for w in load_workbook(io.BytesIO(b),read_only=True,data_only=True):
            print(w.title,w.max_row)
            for j,r in enumerate(w.values):
                if j<7 or any(any(k in str(v).lower() for k in ('tension','uplift','anchor','lateral')) for v in r):print('metadata',j,[(i,x[:35]) for i,x in enumerate(r) if isinstance(x,str)][:16])
