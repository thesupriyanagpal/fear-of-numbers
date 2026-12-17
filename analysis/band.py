from analyse import *
import json
d=read('mirror.sav').dropna(subset=['ANXMAT']+w+pv)
out={}
for name,g in d.groupby('CNT'):
 if len(g)<100:continue
 rows=[]
 for j in range(6):
  a=g[np.searchsorted([-1,-.5,0,.5,1],g.ANXMAT,side='right')==j]
  if len(a)<50:
   rows.append(None);continue
  weights=a[w].values.T
  b=(weights/weights.sum(1,keepdims=True))@a[pv].values
  v=((b[1:]-b[0])**2).sum(0).mean()/20+1.1*b[0].var(ddof=1)
  y=b[0].mean()
  rows.append([round(x,2) for x in [y,y-1.96*np.sqrt(v),y+1.96*np.sqrt(v)]]+[len(a)])
  assert abs(y-np.average(a[pv].mean(axis=1),weights=a[w[0]]))<1e-6
 out[name]=rows
print(len(out),len(d),out['Japan'])
json.dump(out,open('bands.json','w'),allow_nan=False)
