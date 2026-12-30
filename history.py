from cork import *
import re
def audit():
    w=cork()
    for i,t in enumerate(w):
        h=list(t.values)
        cols=[(j,k) for j,r in enumerate(h) for k,v in enumerate(r) if isinstance(v,str) and ('load' in v.lower() or 'kn' in v.lower())]
        print('ID',i+1,t.title[:16],str(h[1][0])[:35],cols[:10])
    for i in range(2):
        z=download(i)
        for f in z.namelist():
            if f.endswith('.xlsx'):
                with zipfile.ZipFile(io.BytesIO(z.read(f))) as v:
                    if 'xl/sharedStrings.xml' not in v.namelist():continue
                    s=v.read('xl/sharedStrings.xml').decode(errors='ignore').lower().split('</si>')
                    matches=[re.sub('<[^>]+>','',r)[:140] for r in s if any(x in r for x in ('ireland','cork','flynn'))]
                    if matches:print('ref',i,f[:40],matches[:7])
if __name__=='__main__':audit()
