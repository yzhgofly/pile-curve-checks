"""Independent interval check via LP over the union of two cones of divided differences."""
import numpy as np
from scipy.optimize import linprog
from rule import predict
rng=np.random.default_rng(17311)
err=[]
for i in range(300):
    x=np.cumsum(np.r_[0.,rng.uniform(.3,2.7,4)])
    y=rng.normal(0,4,5)
    d=[0,.05,.1][i%3]
    D=np.eye(5)
    for j in (1,2,3):
        D=np.diff(D,axis=0)/(x[j:]-x[:-j])[:,None]
    bounds=[(v-d,v+d) for v in y]
    bounds[2]=(None,None)
    L,lo,hi,*_=predict((x[0],y[0]),(x[1],y[1]),x[2],(x[3],y[3]),(x[4],y[4]),d)
    for sign,expected in [(1,hi),(-1,lo)]:
        opts=[]
        for k in [1,-1]:
            r=linprog(sign*np.eye(5)[2],A_ub=k*D,b_ub=np.zeros(2),bounds=bounds)
            if r.success:opts.append(r.fun)
            else:assert r.status==2
        err.append(abs(L+sign*(d-min(opts))-expected))
print('LP interval endpoint count and max discrepancy',len(err),max(err))
assert max(err)<1e-6
