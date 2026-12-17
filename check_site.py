import csv,json,math
from pathlib import Path
base=Path(__file__).resolve().parent
s=(base/'public/index.html').read_text(encoding='utf8')
def extract(k):
    return json.JSONDecoder().raw_decode(s.split('const '+k+'=',1)[1])[0]
assert 'Dr. Supriya Nagpal' in s and 'id="story"' in s
for k,f in [('bandResults','bands'),('linkedData','extras')]:
    a=extract(k)
    assert a==json.loads((base/'analysis'/(f+'.json')).read_text())
    assert len(a)==76 and all(len(x)==6 for x in a.values())
r=extract('data')
with (base/'analysis/results.csv').open(encoding='utf8') as stream:
    rows=list(csv.DictReader(stream))
assert len(r)==len(rows)
for a,b in zip(r,rows):
    for k,v in b.items():
        if k in ('country','metric'):assert a[k]==v
        elif v:assert math.isclose(a[k],float(v),abs_tol=1e-10)
        else:assert a[k] is None
print('Verified',len(rows),'model rows and six anxiety bands for 76 systems.')
