"""Run from the project directory with the PISA 2022 SPSS student file."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, duckdb, pyreadstat, numpy as np, pandas as pd
from pathlib import Path
from math import erfc
w=['W_FSTUWT']+['W_FSTURWT'+str(i) for i in range(1,81)]
pv=[f'PV{i}MATH' for i in range(1,11)]
fields=['CNT','CNTSTUID','ANXMAT','TEACHSUP','MATHEFF','ESCS']+w+pv
def read(path):
    raw,meta=pyreadstat.read_sav(path,usecols=fields)
    assert set(fields)<=set(raw),set(fields)-set(raw)
    raw['CNT']=raw.CNT.replace(meta.variable_value_labels['CNT'])
    for key in fields[2:6]:
        raw.loc[raw[key]>=95,key]=np.nan
    print(len(raw),{k:meta.column_names_to_labels[k] for k in fields[2:6]})
    db=duckdb.connect()
    db.register('raw',raw)
    db.execute(Path('clean.sql').read_text())
    assert db.execute('select max(copies) from students').fetchall()[0][0]==1
    return db.execute('select * from students').df()
def estimate(d,kind):
    cols={'mean':['ANXMAT'],'support':['TEACHSUP','ANXMAT'],'confidence':['MATHEFF','ESCS']+pv,
          'other':['ANXMAT']+pv,'overlap':['ANXMAT']+pv,'correlation':['ANXMAT']+pv}[kind]
    a=d.dropna(subset=cols+w)
    if len(a)<100:return
    W=a[w].to_numpy().T
    W=W/W.sum(1,keepdims=True)
    x=a[cols[0]].to_numpy()
    if kind=='mean': b=(W@x)[:,None]
    elif kind in ('overlap','other'):
        high=(a[pv].to_numpy()>=606.99).astype(float)
        if kind=="other":high=1-high
        if high.sum(0).min()<30:return
        b=100*(W@(high*(x>=1)[:,None]))/(W@high)
    else:
        y=a[['ANXMAT'] if kind=='support' else pv].to_numpy()
        cov=lambda x,y:W@(x[:,None]*y)-(W@x)[:,None]*(W@y)
        var=lambda x:cov(x,x[:,None])
        if kind=='correlation': b=cov(x,y)/np.sqrt(var(x)*(W@(y*y)-(W@y)**2))
        elif kind=='support': b=cov(x,y)/var(x)
        else:
            z=a.ESCS.to_numpy()
            xz=cov(x,z[:,None])
            b=(cov(x,y)*var(z)-cov(z,y)*xz)/(var(x)*var(z)-xz*xz)
    if not np.isfinite(b).all():return
    m=b.shape[1]
    point=b[0].mean()
    sampling=((b[1:]-b[0])**2).sum(0).mean()/20
    se=np.sqrt(sampling+((1+1/m)*b[0].var(ddof=1) if m>1 else 0))
    if se>0:return [len(a),point,se,point-1.96*se,point+1.96*se,erfc(abs(point/se)/np.sqrt(2)) if kind in ('support','confidence','correlation') else None]
if __name__=='__main__':
    rows=[]
    for country,d in read(sys.argv[1]).groupby('CNT'):
        print(country,flush=True)
        for k in ['mean','overlap','other','correlation','support','confidence']:
            r=estimate(d,k)
            if r:rows.append([country,k]+r)
    out=pd.DataFrame(rows,columns='country metric n value se low high p'.split())
    out.to_csv('results.csv',index=False)
    print("Saved results.csv. Run rebuild.py after generating the band files.")
