from score import *
def summary(name,ps):
    if not ps:return
    vs=[v for p in ps for v in rows(p)]
    print(name,'n,w,fail,hit,miss,fp,tn,inside',len(ps),len(vs),sum(v[0]>.5 for v in vs),
          sum(v[0]>.5 and v[3]>.5 for v in vs),sum(v[0]>.5>=v[3] for v in vs),
          sum(v[3]>.5>=v[0] for v in vs),sum(max(v[0],v[3])<=.5 for v in vs),sum(v[6] for v in vs))
    print(name,'equal errors',*[round(mean(mean(v[z] for v in rows(p)) for p in ps),4) for z in range(3)])
    print(name,'additional precision flags, errors',sum(v[3]>.5>=v[5] for v in vs),sum(v[3]>.5>=v[5] and v[0]>.5 for v in vs))
    print(name,'uncertain nonflags, errors',sum(v[8]>.5>=v[3] for v in vs),sum(v[8]>.5>=v[3] and v[0]>.5 for v in vs))
    print(name,'same count hits',*[round(top(vs,j,sum(v[3]>.5 for v in vs)),2) for j in (3,4,5,8,9)])
