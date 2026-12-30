"""Duffy, Gavin, de Lange, Korff. https://doi.org/10.4121/78720ecb-daf4-4676-b5f4-281e93e4388a CC BY 4.0.
Second transfer, unchanged rule; no source files redistributed."""
from field import *
def delft():
    f='/tmp/delft.zip'
    if not os.path.isfile(f):subprocess.run(['curl','-fsSL','--max-time','410','https://data.4tu.nl/file/78720ecb-daf4-4676-b5f4-281e93e4388a/8b27cbf5-53d0-4529-a034-dc1d59c81ec5','-o',f],check=True)
    with open(f,'rb') as fh:assert hashlib.file_digest(fh,'md5').hexdigest()=='3e24103d8d23744e423f958254e2fd64'
    return zipfile.ZipFile(f)
if __name__=='__main__':
    a=delft()
    print(list(dict.fromkeys(re.sub('[0-9]+','N',k) for k in a.namelist() if k.lower().endswith(('.csv','.txt','.md','.py'))))[:36])
    for k in a.namelist():
        if k.lower().endswith(('_topside.csv','_datums.csv')):print(k,a.open(k).readline()[:160])
