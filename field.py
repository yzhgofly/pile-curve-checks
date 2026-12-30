"""Duffy et al., 4TU.ResearchData, Amaliahaven v1, CC BY 4.0. No raw observations exported."""
import subprocess, zipfile, re, hashlib, collections, os
def data():
    url='https://data.4tu.nl/file/8a27f456-66f0-4e3b-a0ac-4f776926644d/f84af399-4e3c-4c26-937f-6e04b1a98399'
    f='/tmp/a.zip'
    if not os.path.exists(f):subprocess.run(['curl','-fsSL','--max-time','320','--retry','1',url,'-o',f],check=True)
    with open(f,'rb') as source:assert hashlib.file_digest(source,'md5').hexdigest()=='5b1ad8b9d4b7942766a58d6d9bae14cb'
    return zipfile.ZipFile(f)
if __name__=='__main__':
    a=data()
    print(collections.Counter(k.rsplit('.',1)[-1] for k in a.namelist() if '.' in k).most_common(12))
    print(list(dict.fromkeys(re.sub(r'[0-9]+','N',k) for k in a.namelist() if k.lower().endswith(('.csv','.txt','.xlsx','.md','.pdf'))))[:60])
