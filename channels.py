from field import *
import csv,io
def table(a,k):
    return list(csv.DictReader(io.StringIO(a.read(k).decode('utf-8-sig'))))
if __name__=='__main__':
    a=data()
    for k in a.namelist():
        if k.endswith('_datums.csv'):
            rows=table(a,k)
            print(k.split('/')[-2], list(dict.fromkeys(str(r['sensortype']) for r in rows))[:6], [re.sub('[0-9.]+','N',str(r['Descr'])) for r in rows][:14],re.sub('[0-9]','x',list(rows[0].values())[2]))
        if k.endswith('_topside.csv'):
            rows=table(a,k)
            print('unit check',k.split('/')[-2],re.sub('[0-9]','x',rows[0]['timestamp']),[(c,sum(bool(r.get(c)) for r in rows),round(max(abs(float(r[c])) for r in rows if r.get(c)),1) if any(r.get(c) for r in rows) else None) for c in ['F_total','lvdt1','lvdt2','lvdt3','lvdt4']])
        if k.endswith('.py'):
            lines=a.read(k).decode(errors='ignore').splitlines()
            print('metadata',k,[x.strip()[:95] for x in lines if any(w in x.lower() for w in ['lvdt','f_total','kn]','(kn)','[mm]','(mm)'])][:12])
