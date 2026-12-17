from analyse import *
import json
d=read('mirror.sav').dropna(subset=['ANXMAT']+w+pv)
def stat(a,y):
 if len(a)<50:return None
 weights=a[w].values.T
 b=(weights/weights.sum(1,keepdims=True))@y
 v=((b[1:]-b[0])**2).sum(0).mean()/20
 if b.shape[1]>1:v+=1.1*b[0].var(ddof=1)
 m=b[0].mean()
 return [round(float(x),4) for x in [m,m-1.96*np.sqrt(v),m+1.96*np.sqrt(v)]]+[len(a)]
out={}
for name,g in d.groupby('CNT'):
 if len(g)<100:continue
 bins=np.searchsorted([-1,-.5,0,.5,1],g.ANXMAT,side='right')
 rows=[]
 for j in range(6):
  a=g[bins==j]
  b=a.dropna(subset=['MATHEFF'])
  rows.append([stat(g,100*(bins==j)[:,None]) if len(a)>=50 else None,stat(a,100*(a[pv].values>=606.99)),stat(b,b[['MATHEFF']].values)])
 out[name]=rows
 assert abs(sum(100*g.W_FSTUWT[bins==i].sum()/g.W_FSTUWT.sum() for i in range(6))-100)<1e-6
json.dump(out,open('extras.json','w'),allow_nan=False)
print(len(out),out['Japan'][-1])
