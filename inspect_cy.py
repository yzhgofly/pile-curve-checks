from external import *
for t in list(book())[2:]:
    rows=list(t.values)
    d=next((i for i,x in enumerate(rows[3]) if 'direction' in str(x).lower()),None)
    if not d:continue
    import re
    print(t.title,collections.Counter(re.sub('[0-9A-Za-z]','X',str(r[d+4]))[:35] for r in rows[6:]).most_common(3))
with zipfile.ZipFile('/tmp/cy.zip') as z:
    with zipfile.ZipFile(io.BytesIO(next(z.read(k) for k in z.namelist() if k.endswith('.xlsx')))) as w:
        print(collections.Counter(k.split('/')[1] for k in w.namelist() if k.startswith('xl/')))
