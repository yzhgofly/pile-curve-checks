"""Post-hoc diagnostic only. Do not change fitted models or alarm rules."""
import numpy as np
from score import top
def diagnostic(W,external):
    for d in (.0,.05,.1):
        n=contradict=flag=miss=0
        for _,p in external:
            for j in range(2,len(p)-2):
                y=[v for _,v in p[j-2:j+3]]
                n+=1
                feasible=lambda a:all(x<=z+2*d+1e-10 for k,x in enumerate(a) for z in a[k+1:])
                contradict+=not feasible(y)
                L=y[1]+(y[3]-y[1])*(p[j][0]-p[j-1][0])/(p[j+1][0]-p[j-1][0])
                review=(not feasible(y[:2]+y[3:])) or max(abs(L-max(y[:2])+2*d),abs(L-min(y[3:])-2*d))>.5+1e-9
                flag+=review
                miss+=(not review) and abs(L-y[2])>.5
        print('weak stress d n incompatible flag miss',d,n,contradict,flag,miss)
    groups=[W[W[:,10]==s] for s in sorted(set(W[:,10]))]
    print('expected half quota by site',sum(len(g)/2 for g in groups),[round(float(sum((top(g,j,len(g)//2)+top(g,j,(len(g)+1)//2))/2 for g in groups)),3) for j in [1,2,3,4,5,7,14]])
    for j in [1,2,3,4,5,7,14]:
        print('same total alternate site assignment',j,[sum(top(g,j,len(g)//2+(len(g)%2 if n%2==side else 0)) for n,g in enumerate([x for x in groups if len(x)%2]))+sum(top(g,j,len(g)//2) for g in groups if not len(g)%2) for side in [0,1]])
    rng=np.random.default_rng(9001)
    A=[]
    for _ in range(2000):
        w=np.concatenate([groups[i] for i in rng.integers(0,len(groups),len(groups))])
        k=round(len(w)/2)
        A.append([top(w,14,k)-top(w,i,k) for i in (2,3,4)])
    print('cluster percentile LR minus S M D half',np.quantile(A,[.025,.5,.975],axis=0))
    for num,den in [(1,4),(1,2),(3,4)]:
        q=[round(len(g)*num/den) for g in groups]
        print('site capacity',num,den,sum(q),sum(v==0 for v in q))
    print('H flags not requiring monotone review:',int(sum((W[:,7]>.5)&(W[:,8]==0))))
    for name,rr,hh,gg in [('A',(757,89),(976,34),(1974,0)),('B',(885,65),(1305,19),(2232,0)),('C',(30,5),(47,4),(76,0))]:
        slope=lambda a,b:(b[0]-a[0])/(a[1]-b[1])
        print('work slopes R-H H-G R-G',name,slope(rr,hh),slope(hh,gg),slope(rr,gg))
    # exact ambiguity counts: if both categories possible validation cannot be automatic
    print('scalar absolute checks',sum(W[:,8]),sum(W[:,0]))
