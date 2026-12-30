"""Metadata inventory only. No redistribution of data files."""
import hashlib, subprocess, zipfile, rarfile, collections, io
from pathlib import Path
from openpyxl import load_workbook
sources=[
('xpc9sj2tr2','7fae31f4-443d-4624-a46b-bafef8d7c839','57d129a3e3367fbbaf8d3d2f98410913a8e8c4fd6ec00c6a41ec9ea273aefa89'),
('46sggj2sdk','bc8ab6ac-a871-4965-b9cc-7e9e5d24febe','a819d02404b42938f6ae2a89bd839eb48cf119af0e800de303aaf32582184947')]
def download(i):
    ds,f,sha=sources[i]
    url=f'https://data.mendeley.com/public-files/datasets/{ds}/files/{f}/file_downloaded'
    target=f'/tmp/source{i}'
    for link in [f'https://data.mendeley.com/public-api/zip/{ds}/download/1',f'https://data.mendeley.com/datasets/{ds}/1/files/{f}/file_downloaded',url]:
        if subprocess.run(['curl','-fsSL','--max-time','60',link,'-o',target]).returncode: continue
        if hashlib.sha256(Path(target).read_bytes()).hexdigest()==sha: break
        if zipfile.is_zipfile(target):
            with zipfile.ZipFile(target) as z:
                for name in z.namelist():
                    if name.lower().endswith(('.zip','.rar')) and z.getinfo(name).file_size<30000000:
                        content=z.read(name)
                        if hashlib.sha256(content).hexdigest()==sha:
                            Path(target).write_bytes(content)
                            break
        if hashlib.sha256(Path(target).read_bytes()).hexdigest()==sha: break
    else: raise ValueError('No verified archive')
    if hashlib.sha256(Path(target).read_bytes()).hexdigest()!=sha: raise ValueError('version mismatch')
    return (rarfile.RarFile if i else zipfile.ZipFile)(target)
if __name__=='__main__':
    for i in range(2):
        try: a=download(i)
        except ValueError:
            print('unavailable',i)
            continue
        print(i,collections.Counter(Path(k).suffix.lower() for k in a.namelist()),flush=True)
        for k in [k for k in a.namelist() if k.lower().endswith('.xlsx')][:3]:
            w=load_workbook(io.BytesIO(a.read(k)),read_only=True,data_only=True)
            print(len(w.sheetnames),w.sheetnames[:8])
            for t in list(w)[:3]:
                print(t.max_row,t.max_column)
                print([x[:45] for r in t.iter_rows(max_row=18,max_col=18,values_only=True) for x in r if isinstance(x,str) and any(z in x.lower() for z in ('load','pile','settle','displ','kn','mm','test','compress'))][:18])
