"""Long and Flynn, DOI 10.17632/8dgfnm7wy7.1, CC BY 4.0. Only aggregate results published."""
from audit import *
def cork():
    subprocess.run(['curl','-fsSL','--retry','2','--max-time','130','https://data.mendeley.com/public-api/zip/8dgfnm7wy7/download/1','-o','/tmp/ireland.zip'],check=True)
    z=zipfile.ZipFile('/tmp/ireland.zip')
    for f in z.namelist():
        if f.endswith('pile tests details.xlsx'):
            data=z.read(f)
            assert hashlib.sha256(data).hexdigest()=='5ebdc9cb03a19391dfa6d4712420767c3770533e58bcc3b19dd8a257e9fe981a'
            return load_workbook(io.BytesIO(data),read_only=True,data_only=True)
    raise RuntimeError('source name')
if __name__=='__main__':
    w=cork()
    print('workbook',len(w.sheetnames),collections.Counter((s.max_row,s.max_column) for s in w).most_common(8))
    for t in list(w)[:3]:
        for j,r in enumerate(t.iter_rows(max_row=15,values_only=True)):
            s=[(i,x[:40]) for i,x in enumerate(r) if isinstance(x,str) and any(word in x.lower() for word in ('load','sett','disp','time','pile','mm','kn','test','site','date','type'))]
            if s:print(j,s[:16])
    for i in range(2):
        z=download(i)
        stats=collections.Counter()
        for f in z.namelist():
            if f.endswith('.xlsx'):
                with zipfile.ZipFile(io.BytesIO(z.read(f))) as w:
                    s=b' '.join(w.read(n).lower() for n in w.namelist() if n.endswith('.xml') and ('worksheets/sheet' in n or 'sharedStrings' in n))
                    for term in (b'cork',b'ireland',b'flynn'):
                        if term in s:stats[term]+=1
        print('source flags',i,stats)
