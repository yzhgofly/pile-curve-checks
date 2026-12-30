from check import profiles,test,mean,median
from rule import predict
from math import sqrt
import random
def rows(p,delta=.05):
    out=[]
    for j in range(2,len(p)-2):
        x,y=p[j]
        L,lo,hi,R,S,U,mid=predict(p[j-2],p[j-1],x,p[j+1],p[j+2],delta)
        e,pc,ok,B,_=test(p,j)
        assert abs(e-(L-y))<1e-6
        # coarser deterministic fallback under monotone latent response, no curvature sign restriction
        M=max(abs(L-p[j-1][1]),abs(L-p[j+1][1]))+2*delta
        out.append((abs(e),abs(pc),abs(mid-y),R,S,U,lo-1e-8<=e<=hi+1e-8,hi-lo,M,abs(e-pc),x/p[-1][0] if p[-1][0] else 0))
    return out
def key(p):
    return tuple((round(q,5),round(s,5)) for q,s in p)
def report(name,curves,details=False):
    groups=[rows(p) for p in curves]
    V=sum(groups,[])
    if not V:return
    print(name,'N W',len(groups),len(V),'equal MAEs',*[round(mean(mean(v[j] for v in g) for g in groups),5) for j in range(3)],'cover',sum(v[6] for v in V),'med_width',round(median(v[7] for v in V),4))
    def count(vs,T=.5,j=3):
        return tuple(sum((v[0]>T)==fail and (v[j]>T)==flag for v in vs) for fail,flag in [(True,True),(True,False),(False,True),(False,False)])
    print(name,'TP FN FP TN rule/span/no_noise/mono/PCHIPdiff',*[count(V,j=j) for j in (3,4,5,8,9)])
    print('groups any failure,miss,fp,flag',*[sum(any(fn(v) for v in g) for g in groups) for fn in (lambda v:v[0]>.5,lambda v:v[0]>.5>=v[3],lambda v:v[3]>.5>=v[0],lambda v:v[3]>.5)])
    k=sum(v[3]>.5 for v in V)
    print('same review budget hits w fractional ties',*[round(top(V,j,k),2) for j in (3,4,5,8,9)])
    if details:
        for d in [0,.05,.1]:
            z=[v for p in curves for v in rows(p,d)]
            print(name,'delta',d,'T=.25,.5,1',*[count(z,t) for t in [.25,.5,1]],'cover',sum(v[6] for v in z))
        print('last quarter / rest',count([v for v in V if v[10]>=.75]),count([v for v in V if v[10]<.75]))
        rng=random.Random(724)
        stats=[]
        for _ in range(1000):
            tp,fn,fp,tn=count(sum(rng.choices(groups,k=len(groups)),[]))
            if tp+fn:stats.append(tp/(tp+fn))
        if stats:print('pile bootstrap recall',*[round(sorted(stats)[int(a*len(stats))],4) for a in [.025,.975]])
def top(V,j,k):
    if not k:return 0.
    pivot=sorted((v[j] for v in V),reverse=True)[k-1]
    high=[v for v in V if v[j]>pivot]
    tied=[v for v in V if v[j]==pivot]
    return sum(int(v[0]>.5) for v in high)+(k-len(high))*mean(int(v[0]>.5) for v in tied)
def dev():
    seen=set()
    for i in range(2):
        curves=[]
        for p in profiles(i):
            if len(p)>=5 and key(p) not in seen:
                curves.append(p)
                seen.add(key(p))
        report(['CFA','DCIS'][i],curves)
    return seen
if __name__=='__main__':
    dev()
    p=[(x,2*(x-(1.01)**.5+sqrt((x-1)**2+.01))) for x in (0,.5,1,1.5,2)]
    print('convex sign reversal control',rows(p))
    assert rows(p)[0][0]>.5>=rows(p)[0][3]
