"""Independent checks against weighted least squares and direct replicate means."""
import analyse as a
import numpy as np
rng=np.random.default_rng(42)
d=a.pd.DataFrame(rng.normal(size=(900,len(a.fields))),columns=a.fields)
d[a.w]=rng.uniform(.1,3,(900,81))
d[a.pv]=d[a.pv]*90+510
weights=d[a.w[0]].to_numpy()
def ls(cols,targets):
    X=np.column_stack([np.ones(len(d)),d[cols]])
    root=np.sqrt(weights[:,None])
    return np.linalg.lstsq(X*root,d[targets].values*root,rcond=None)[0][1].mean()
def check(k,b):
    np.testing.assert_allclose(a.estimate(d,k)[1],b,atol=1e-10)
check('confidence',ls(['MATHEFF','ESCS'],a.pv))
check('support',ls(['TEACHSUP'],['ANXMAT']))
check('correlation',np.mean([np.cov(d.ANXMAT,d[y],aweights=weights)[0,1]/np.sqrt(np.prod(np.diag(np.cov(d.ANXMAT,d[y],aweights=weights)))) for y in a.pv]))
def share(y):
    idx=d[y]>=606.99
    return np.average(d.ANXMAT[idx]>=1,weights=weights[idx])*100
check('overlap',np.mean(list(map(share,a.pv))))
means=np.array([np.average(d.ANXMAT,weights=d[y]) for y in a.w])
np.testing.assert_allclose(a.estimate(d,'mean')[2],np.sqrt(np.sum((means[1:]-means[0])**2)/20))
print('All checks passed.')
