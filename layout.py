from audit import *
for i in range(2):
    a=download(i)
    files=[k for k in a.namelist() if k.lower().endswith('.xlsx')]
    for k in (files[:1]+files[5:6] if not i else files[-1:]):
        w=load_workbook(io.BytesIO(a.read(k)),read_only=True,data_only=True)
        t=w['Data'] if not i else w.active
        for n,r in enumerate(t.iter_rows(max_row=14,values_only=True)):
            print(n, ' '.join(str(j)+':'+x[:25] for j,x in enumerate(r) if isinstance(x,str) and n<5 and (j>55 or 'pile' in x.lower()))[:1450] if n<5 else [j for j,x in enumerate(r) if j>=60 and x is not None][:18])
