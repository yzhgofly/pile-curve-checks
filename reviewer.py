from score import *
import numpy as np
def review(W,ps):
    idx=0
    pos=[]
    missed=[]
    for site,p in ps:
        for j in range(2,len(p)-2):
            pos.append(j-2)
            row=W[idx]
            assert int(site)==row[10]
            idx+=1
            if row[0] and row[1]<=.5:
                (x0,y0),(x1,y1),(x,y),(x2,y2),(x3,y3)=p[j-2:j+3]
                L,lo,hi,_,_,_,_=predict(p[j-2],p[j-1],x,p[j+1],p[j+2],0)
                assert (L-y-lo)*(L-y-hi)>0
                h=x2-x1
                a,b=x-x1,x2-x
                u=a*b*((y2-y1)/h-(y1-y0)/(x1-x0))/(h+x1-x0)
                v=a*b*((y3-y2)/(x3-x2)-(y2-y1)/h)/(h+x3-x2)
                assert abs(lo-min(u,v))<1e-7
                if L-y>hi:d=min((L-y-u)/(2+2*a*b/((x1-x0)*(h+x1-x0))),(L-y-v)/(2+2*a*b/((x3-x2)*(h+x3-x2))))
                else:d=min((u-L+y)/(2+2*a*b/((x1-x0)*(h+x1-x0))),(v-L+y)/(2+2*a*b/((x3-x2)*(h+x3-x2))))
                missed.append(d)
    print('review: five point mismatch and minimum compatible d range count over .10',len(missed),min(missed),max(missed),sum(d>.1 for d in missed))
    print('review: site composition, n positive, informative mixed, zero capacity, sites with misses',len(set(W[W[:,0]==1,10])),sum(0<sum(W[W[:,10]==i,0])<sum(W[:,10]==i) for i in set(W[:,10])),sum(sum(W[:,10]==i)==1 for i in set(W[:,10])),sorted([int(sum((W[:,10]==i)&(W[:,0]==1)&(W[:,1]<=.5))) for i in set(W[:,10])])[-3:])
    for k in [30,40,47,76]:
        print('review: budget',k,[round(float(top(W,i,k)),3) for i in (1,2,3,4,5,7,14)])
    for n in range(5):
        v=W[np.array(pos)%5==n]
        if len(v):
            print('review: offset, n, sites, bad, flags/miss R H G',n,len(v),len(set(v[:,10])),int(sum(v[:,0])),[(int(sum(v[:,i]>.5)),int(sum((v[:,i]<=.5)&(v[:,0]==1)))) for i in [1,7,8]])
    for delta in (0,.05,.1,.2):
        V=[v for _,p in ps for v in rows(p,delta)]
        print('review: delta, R flagged, missed',delta,sum(v[3]>.5 for v in V),sum(v[3]<=.5<v[0] for v in V))
