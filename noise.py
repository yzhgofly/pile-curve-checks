"""Blind ordinate perturbation scenario: do not alter the hidden target or evaluation set."""
from score import rows
from rule import predict
from random import Random
def noise(ps):
    r=Random(53443)
    for amp in (.05,.10):
        outcomes=[]
        for _ in range(250):
            tp=fn=fp=tn=flip=0
            for p in ps:
                truth=rows(p)
                pp=[(x,y+r.uniform(-amp,amp)) for x,y in p]
                for j,v in enumerate(truth,2):
                    L,_,_,R,*_=predict(pp[j-2],pp[j-1],p[j][0],pp[j+1],pp[j+2],.05)
                    bad=abs(L-p[j][1])>.5
                    flag=R>.5
                    flip+=flag!=(v[3]>.5)
                    tp+=bad and flag
                    fn+=bad and not flag
                    fp+=flag and not bad
                    tn+=not flag and not bad
            outcomes.append((tp,fn,fp,tn,flip))
        print('simulated perturbation amplitude and means TP FN FP TN changed',amp,[sum(t)/len(t) for t in zip(*outcomes)])
    for j in range(len(ps)):
        block=sum([rows(p) for i,p in enumerate(ps) if i!=j],[])
        print('omit one N failure miss',len(block),sum(v[0]>.5 for v in block),sum(v[0]>.5>=v[3] for v in block))
