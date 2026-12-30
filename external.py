from audit import *
def book():
    ds='x6c63j8bv8'
    sha='432662abd664f66df0df68a7881276a0c91bedca79db5da659c5a58fb2abdca2'
    subprocess.run(['curl','-fsSL','--retry','2',f'https://data.mendeley.com/public-api/zip/{ds}/download/1','-o','/tmp/cy.zip'],check=True)
    with zipfile.ZipFile('/tmp/cy.zip') as a:
        data=next(a.read(k) for k in a.namelist() if k.endswith('.xlsx'))
    assert hashlib.sha256(data).hexdigest()==sha
    return load_workbook(io.BytesIO(data),read_only=True,data_only=True)
if __name__=='__main__':
    for t in book():
        print('sheet',t.title,t.max_row,t.max_column)
        for j,r in enumerate(t.iter_rows(max_row=10,values_only=True)):
            fields=[(i,x[:38]) for i,x in enumerate(r) if isinstance(x,str) and any(y in x.lower() for y in ('load','pile','mm','kn','comp','disp','test','sett','id','type','case','shaft'))]
            if fields: print(j,fields[:20])
