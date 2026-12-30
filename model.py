from score import *
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
def records(curves,T):
    for site,p in curves:
        if len(p)<5:continue
        for j,v in enumerate(rows(p),2):
            (x0,y0),(x1,y1),(x,y),(x2,y2),(x3,y3)=p[j-2:j+3]
            A,a,b,C=x1-x0,x-x1,x2-x,x3-x2
            h=a+b
            l,m,r=(y1-y0)/A,(y2-y1)/h,(y3-y2)/C
            R,S,M,D,U=(v[i] for i in (3,4,8,9,5))
            gap=abs(a*b*((m-l)/(A+h)-(r-m)/(C+h)))
            obs=(y0,y1,y2,y3)
            feasible=all(i<=j+.1+1e-9 for k,i in enumerate(obs) for j in obs[k+1:])
            L=y1+a*m
            mn,mx=L-min(y2,y3)-.1,L-max(y0,y1)+.1
            safe=feasible and max(abs(mn),abs(mx))<=T+1e-9
            yield (int(v[0]>T),R,S,M,D,U,gap,max(R,M/4),int(not safe),1/len(range(2,len(p)-2)),site,v[0],v[1],int(feasible))
def fit(X,T):
    wt=X[:,9].copy()
    for y in (0,1):
        i=X[:,0]==y
        wt[i]*=len(X)/2/wt[i].sum()
    Z=np.log1p(X[:,1:7]/T)
    scaler=StandardScaler().fit(Z,sample_weight=wt)
    lr=LogisticRegression(C=1,max_iter=2000).fit(scaler.transform(Z),X[:,0],sample_weight=wt)
    return lambda V:lr.decision_function(scaler.transform(np.log1p(V[:,1:7]/T)))
def conf(y,flag):
    return [int(np.sum((y==a)&(flag==b))) for a,b in ((1,1),(1,0),(0,1),(0,0))]
def results(label,V,pred,T):
    y=V[:,0];W=np.column_stack([V,pred(V)])
    print(label,T,'windows,curves,sites,bad',len(y),round(V[:,9].sum()),len(set(V[:,10])),int(y.sum()),'R/H/M/safe-only',*(conf(y,V[:,i]>t) for i,t in [(1,T),(7,T),(3,T),(8,.5)]))
    if T!=.5:return
    print('paired equal MAE',np.average(V[:,11:13],axis=0,weights=V[:,9]),'infeasible',int(sum(V[:,13]==0)))
    for k in (int(sum(V[:,1]>T)),*[round(len(y)*p) for p in (.25,.50,.75)]):
        print('budget',k,'R S M D U H LR',*[round(float(top(W,i,k)),2) for i in (1,2,3,4,5,7,14)])
    print('miss sites R H',*[len(set(V[(y==1)&(V[:,i]<=T),10])) for i in (1,7)])
    return W
