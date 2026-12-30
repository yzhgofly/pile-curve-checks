from external import *
for t in list(book())[2:]:
    rows=list(t.values)
    d=next((i for i,x in enumerate(rows[3]) if 'direction' in str(x).lower()),None)
    if not d:continue
    print(t.title,d,[(j,rows[3][j],rows[4][j],rows[5][j],sum(isinstance(r[j],(float,int)) for r in rows[6:]),sum(isinstance(r[j],str) for r in rows[6:])) for j in range(d,d+7)])
