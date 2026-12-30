from model import *
from irish import curves
def run():
    seen=set()
    dev=[]
    for i in (0,1):
        g=[]
        for p in profiles(i,clean=True):
            if len(p)<5 or key(p) in seen:continue
            seen.add(key(p))
            g.append((len(g),p))
        dev.append(g)
    precast=curves(seen.copy(),True)
    external=curves(seen)
    for T in [.5,.25,1.]:
        a,b,c=[np.array(list(records(s,T))) for s in (*dev,external)]
        if T==.5:
            results('CFA',a,fit(b,T),T)
            results('DCIS',b,fit(a,T),T)
        pred=fit(np.concatenate((a,b)),T)
        W=results('CORK',c,pred,T)
        if T==.5:
            from sitecheck import checksites
            checksites(W)
            from robust6 import diagnostic
            diagnostic(W,external)
            from reviewer import review
            review(W,external)
            if precast:results('precast',np.array(list(records(precast,T))),pred,T)
            for desc,sel in [('omit_largest',W[:,10]!=33),('modern',W[:,10]>=20),('first_site_curve_not_assumed',W[:,10]<20)]:
                sub=W[sel]
                print(desc,len(sub),int(sub[:,0].sum()),conf(sub[:,0],sub[:,7]>T),[round(float(top(sub,j,round(len(sub)*.5))),3) for j in (1,2,3,4,5,7,14)])
            ids=sorted(set(W[:,10]))
            for j in [1,7,8]:
                print('site-equal fraction flagged,miss among all',j,[round(float(mean(np.mean(v[W[:,10]==k]) for k in ids)),4) for v in [W[:,j]>T,(W[:,j]<=T)&(W[:,0]>0)]])
            print('R rescued by H, added false positives',*[int(np.sum((W[:,7]>T)&(W[:,1]<=T)&(W[:,0]==z))) for z in [1,0]])
            print('exact check nonflag over tolerance and invalid visible',np.sum((W[:,8]==0)&(W[:,0]==1)),np.sum(W[:,13]==0))
if __name__=='__main__':run()
