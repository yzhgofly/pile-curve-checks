"""Locked before inspecting the CYCU response values. Units kN, mm."""
from math import isclose
def predict(left2,left,x,right,right2,delta=.05):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=left2,left,right,right2
    A,a,b,C=x1-x0,x-x1,x2-x,x3-x2
    assert min(A,a,b,C)>0 and delta>=0
    h=a+b
    l,m,r=(y1-y0)/A,(y2-y1)/h,(y3-y2)/C
    lin=y1+a*m
    u=a*b*(m-l)/(A+h)
    v=a*b*(r-m)/(C+h)
    dl=2*delta*(1+a*b/(A*(A+h)))
    dr=2*delta*(1+a*b/(C*(C+h)))
    lo=min(u-dl,v-dr)
    hi=max(u+dl,v+dr)
    return lin,lo,hi,max(abs(lo),abs(hi)),abs(y2-y1),max(abs(u),abs(v)),lin-(lo+hi)/2
if __name__=='__main__':
    for f in (lambda x:x*x,lambda x:x**3,lambda x:-x**3):
        for z in [1.1,2,2.9]:
            L,lo,hi,*_=predict((0,f(0)),(1,f(1)),z,(3,f(3)),(6,f(6)),0)
            assert lo-1e-8<=L-f(z)<=hi+1e-8
    print('polynomial checks passed')
