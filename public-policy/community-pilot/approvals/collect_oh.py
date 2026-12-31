"""Run in a fresh scratch directory. Keep the rolling release fixed."""
import csv
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/'fcc-bdc'))
import collect

def main():
    names = {r['place'] for r in csv.DictReader(open(ROOT.parent/'votes.csv')) if r['state']=='OH'}
    names.update(['New Albany','Rossford','Marysville','Canton'])
    z = Path('oh.zip')
    if not z.exists():
        z.write_bytes(urlopen(collect.PL+'/Ohio/oh2020.pl.zip').read())
    places, blocks = {}, {}
    with zipfile.ZipFile(z).open('ohgeo2020.pl') as f:
        for line in f:
            r = line.decode('latin1').split('|')
            if r[2]=='160' and r[86] in names:
                assert r[87].endswith((' city',' village'))
                places[r[9]] = r[86]
            if r[2]=='750' and '39'+r[29] in places:
                blocks[r[9]] = '39'+r[29]
    assert set(places.values())==names and len(places)==len(names)
    print(len(blocks), places, flush=True)
    meta = json.load(urlopen(collect.ITEM))
    assert 'June 2026' in meta['title']
    years = {'2025':'_12monthPrevious','2026':''}
    fields = ['ServedBSLs','UnderservedBSLs','UnservedBSLs','ServedBSLsFiber','ServedBSLsCable']
    collect.FIELDS[4] = 'GEOID,'+','.join(f+s for s in years.values() for f in fields)
    keys = sorted(blocks)
    stats = {g:Counter() for g in places}
    for i in range(0,len(keys),60):
        ids = keys[i:i+60]
        cache = Path(f'oh-{i}.json')
        if not cache.exists():
            cache.write_text(json.dumps(collect.fetch(meta['url'],4,ids)))
        rows = json.loads(cache.read_text())
        assert sorted(r['GEOID'] for r in rows)==ids
        for row in rows:
            c = stats[blocks[row['GEOID']]]
            c['blocks'] += 1
            for year,suffix in years.items():
                vals = [row[f+suffix] for f in fields]
                if all(v is None for v in vals):
                    c['null_'+year] += 1
                    continue
                assert None not in vals and min(vals)>=0
                assert max(vals[3:])<=vals[0]
                c['total_'+year] += sum(vals[:3])
                c['fiber_'+year] += vals[3]
                c['cable_'+year] += vals[4]
    assert meta['modified']==json.load(urlopen(collect.ITEM))['modified']
    with (ROOT/'ohio.csv').open('w') as f:
        w = csv.writer(f,lineterminator='\n')
        cols = sorted(set().union(*stats.values()))
        w.writerow(['geoid','place',*cols])
        for g,place in places.items():
            w.writerow([g,place,*[stats[g][k] for k in cols]])

if __name__=='__main__':
    main()
