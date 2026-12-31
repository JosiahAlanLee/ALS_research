"""Collect the extra Ohio geography with the pilot's public FCC layer."""
from pathlib import Path
import sys, json, zipfile
from urllib.request import urlopen
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'fcc-bdc'))
import collect

meta = json.load(urlopen(collect.ITEM))
assert 'June 2026' in meta['title']
if not Path('oh.zip').exists():
    Path('oh.zip').write_bytes(urlopen(collect.PL+'/Ohio/oh2020.pl.zip').read())
ids = []
place = None
with zipfile.ZipFile('oh.zip').open('ohgeo2020.pl') as src:
    for line in src:
        r = line.decode('latin1').split('|')
        if r[2]=='160' and r[87]=='Massillon city':
            place = r[9]
        if r[2]=='750' and '39'+r[29]==place:
            ids.append(r[9])
assert place and len(ids)==len(set(ids))>0
fields = ['TotalBSLs','ServedBSLsFiber','ServedBSLsCable']
collect.FIELDS[4] = 'GEOID,'+','.join(fields)
rows = []
for i in range(0,len(ids),60):
    rows.extend(collect.fetch(meta['url'],4,ids[i:i+60]))
assert sorted(ids)==sorted(r['GEOID'] for r in rows)
assert meta['modified']==json.load(urlopen(collect.ITEM))['modified']
for r in rows:
    a,b,c = [r[f] for f in fields]
    assert a is b is c is None or 0<=min(b,c)<=max(b,c)<=a
out = dict(geoid=place,blocks=len(ids),null_blocks=sum(r[fields[0]] is None for r in rows))
out.update({f:sum(r[f] or 0 for r in rows) for f in fields})
print(out)
(ROOT/'massillon.json').write_text(json.dumps(out,indent=2)+'\n')
