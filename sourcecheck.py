from channels import *
from audit import download
from validate import *
a=data()
for k in a.namelist():
    if k.endswith('.md') or k.endswith('core.py'):
        lines=a.read(k).decode(errors='ignore').splitlines()
        print('metadata',[l[:150] for l in lines if any(st in l.lower() for st in ('p10','dp1','driven','closed-ended','pile type','positive number','s_0','lvdt'))][:25])
    if k.endswith('_datums.csv'):
        t=table(a,k.replace('_datums','_topside'))
        E=[]
        for r in table(a,k):
            if r['Descr'].lower().strip().startswith('step'):E.append(list(r.values())[3])
            elif E:break
        times,ends=parse(t,E)
        if not times:continue
        def step(end):
            rr=t[bisect_left(times,end-60):bisect_right(times,end)]
            return tuple(median(float(r[f]) for r in rr) for f in ['F_total','lvdt1','lvdt2','lvdt3','lvdt4']) if rr else None
        vals=list(filter(None,map(step,ends)))
        print('trend',k.split('/')[-2],[round(v-u,1) for u,v in zip(vals[0],vals[-1])] if vals else '-')
for i in range(2):
    z=download(i)
    for k in z.namelist():
        if not k.lower().endswith('.xlsx'):continue
        with zipfile.ZipFile(io.BytesIO(z.read(k))) as w:
            if 'xl/sharedStrings.xml' not in w.namelist():continue
            strings=w.read('xl/sharedStrings.xml').decode(errors='ignore').lower().split('</si>')
            for t in strings:
                if 'duffy' in t or 'amalia' in t or 'proef' in t:
                    print('citation',i,re.sub('<[^>]*>','',t)[:165])
