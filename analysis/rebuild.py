"""Refresh the three aggregate data arrays without changing the site design."""
import json,csv
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
page=Path('../public/index.html')
s=page.read_text(encoding='utf8')
with open('results.csv',encoding='utf8') as f:
    data=list(csv.DictReader(f))
for row in data:
    for k,v in row.items():
        if k not in ('metric','country'):
            row[k]=int(v) if k=='n' else float(v) if v else None
for key,obj in [('data',data),('bandResults',json.loads(Path('bands.json').read_text())),('linkedData',json.loads(Path('extras.json').read_text()))]:
    mark='const '+key+'='
    assert s.count(mark)==1
    start=s.index(mark)+len(mark)
    old,end=json.JSONDecoder().raw_decode(s,start)
    assert len(old)==len(obj), 'Review country coverage before changing the dashboard'
    s=s[:start]+json.dumps(obj,allow_nan=False).replace('<',r'\u003c')+s[end:]
page.write_text(s,encoding='utf8')
