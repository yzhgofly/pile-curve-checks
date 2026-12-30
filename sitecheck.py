from model import *
def checksites(W):
    ids=sorted(set(W[:,10]))
    wins=[]
    for s in ids:
        group=W[W[:,10]==s]
        k=round(len(group)*.5)
        scores=[top(group,j,k) for j in (1,2,3,4,5,7,14)]
        wins.append(scores)
    A=np.array(wins)
    print('half per site total hits R S M D U H LR',np.sum(A,axis=0))
    print('LR wins tie loss vs S M D',*[tuple(int(sum(v)) for v in [A[:,-1]>A[:,j]+1e-8,abs(A[:,-1]-A[:,j])<=1e-8,A[:,-1]<A[:,j]-1e-8]) for j in (1,2,3)])
    for j in (1,7,8):
        misses=[]; flags=[]
        for s in ids:
            ss=W[W[:,10]!=s]
            flag=ss[:,j]>.5
            y=ss[:,0]
            if sum(y)>0:misses.append(sum(y*~flag)/sum(y))
            flags.append(mean(flag.astype(float)))
        if misses:print('LOSO miss and work range',j,min(misses),max(misses),min(flags),max(flags))
    print('schema all R only, H extra, uncertain H-negative, compatible G-small',[(int(sum(i)),int(sum(W[i,0]))) for i in [W[:,1]>.5,(W[:,1]<=.5)&(W[:,7]>.5),(W[:,7]<=.5)&(W[:,8]>.5),(W[:,8]<=.5)]])
