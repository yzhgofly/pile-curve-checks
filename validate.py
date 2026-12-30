from channels import *
from score import *
from math import isfinite
from datetime import datetime
from bisect import bisect_left,bisect_right
def stamp(x,order):
    x=x.strip()
    for pat in ('%H:%M:%S','%H:%M','%H:%M:%S.%f'):
        try:return datetime.strptime(x,order+' '+pat).timestamp()
        except ValueError:pass
    raise ValueError('format '+re.sub('[0-9]','x',x))
def parse(t,events):
    opts=[]
    for fmt in ['%d/%m/%Y','%m/%d/%Y']:
        try:
            times=[stamp(r['timestamp'],fmt) for r in t]
            ends=[stamp(v,fmt) for v in events]
            if times!=sorted(times):continue
            opts.append((sum(times[0]<=e<=times[-1] for e in ends),times,ends))
        except ValueError:continue
    return max(opts,key=lambda x:x[0])[1:] if opts else ([],[])
def run(seen):
    from groups import summary
    precast=[]
    others=[]
    a=data()
    allsets=collections.defaultdict(list)
    for k in a.namelist():
        if not k.endswith('_datums.csv'):continue
        pid=k.split('/')[-2]
        t=table(a,k.replace('_datums','_topside'))
        E=[]
        for r in table(a,k):
            desc=r['Descr'].lower().strip()
            if desc.startswith('step'):
                E.append(list(r.values())[3])
            elif E:break
        times,ends=parse(t,E)
        print('audit',pid,len(E),len(ends),flush=True)
        for width,keep in [(60,0),(120,0),(60,1),(60,2),(60,3),(60,4)]:
            p=[]
            for end in ends:
                if times[0]>end or end>times[-1]+60:break
                raw=t[bisect_left(times,end-width):bisect_right(times,end)]
                try:
                    pairs=[(float(r['F_total']),mean(float(r['lvdt'+str(j)]) for j in range(1,5) if keep==0 or j==keep)) for r in raw]
                except (ValueError,TypeError,KeyError):break
                if not pairs or not all(isfinite(x) for row in pairs for x in row):break
                q=median(x for x,y in pairs)
                s=median(y for x,y in pairs)
                if p and q<=p[-1][0]:break
                p.append((q,s))
            if (width,keep)==(60,0):print('run',pid,len(p),sum(y[1]>x[1] for x,y in zip(p,p[1:])),key(p) in seen)
            if len(p)<5 or 'bis' in pid or key(p) in seen:continue
            if pid=='P10':p=[(x,-y) for x,y in p]
            if (width,keep)==(60,0):
                (precast if pid in ['P02','P09','P10'] else others).append(p)
            if key(p) not in [key(x) for x in allsets[width,keep]]:allsets[width,keep].append(p)
    summary('precast',precast)
    summary('other',others)
    summary('all',precast+others)
    from noise import noise
    noise(precast+others)
    for params,curves in allsets.items():
        if params==(60,0):report('PORT',curves,True)
        else:
            vs=sum([rows(p) for p in curves],[])
            print('sensitivity',params,len(curves),len(vs),sum(v[0]>.5 for v in vs),sum(v[0]>.5>=v[3] for v in vs),sum(v[3]>.5 for v in vs))
if __name__=='__main__':run(dev())
