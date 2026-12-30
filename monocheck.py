"""Test the exact four-observation monotonicity envelope independently using linear programming."""
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(423)
num=0
gap=[]
for i in range(500):
    y=rng.uniform(-1,1,4)
    if i%2:y.sort()
    d=(0,.05,.1,.25)[i%4]
    feasible=all(a<=b+2*d for j,a in enumerate(y) for b in y[j+1:])
    bounds=[(s-d,s+d) for s in y]
    bounds.insert(2,(None,None))
    for sign in [1,-1]:
        res=linprog(np.eye(5)[2]*sign,A_ub=-np.diff(np.eye(5),axis=0),b_ub=np.zeros(4),bounds=bounds)
        assert res.success==feasible
        if feasible:
            theory=max(y[:2])-2*d if sign==1 else min(y[2:])+2*d
            gap.append(abs(theory-sign*(res.fun-d)))
        else:assert res.status==2
    num+=feasible
print('LP 500 feasible, endpoints, discrepancy',int(num),len(gap),max(gap))
assert max(gap)<1e-7
