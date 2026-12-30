from history import *
for i,t in enumerate(cork(),1):
    H=list(t.values)
    hd=[(j,k) for j,r in enumerate(H) for k,x in enumerate(r) if isinstance(x,str) and 'kn' in x.lower() and 'load' in x.lower()]
    print(i,len(hd),set((H[j][k],str(H[j][k+1])[:24] if k+1<len(H[j]) else '') for j,k in hd))
    if i in (8,19,32,33) or not hd:print('types',i,[(j,[(n,str(x)[:28]) for n,x in enumerate(r) if isinstance(x,str)]) for j,r in enumerate(H[:7]) if j>=2][:6])
z=download(1)
for k in z.namelist():
    if not k.endswith('(SLT).xlsx'):continue
    t=load_workbook(io.BytesIO(z.read(k)),read_only=True,data_only=True)['Database']
    for j,r in enumerate(t.values):
        if j<3:print('cols',j,[(m,x) for m,x in enumerate(r[:15]) if isinstance(x,str)])
        if any('flynn' in str(x).lower() for x in r):print('source',j,[(m,x[:33]) for m,x in enumerate(r[:10]) if isinstance(x,str)])
