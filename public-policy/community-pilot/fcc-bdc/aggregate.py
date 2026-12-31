"""Convert the two cached Esri layers to non-overlapping place and provider totals."""
import csv
import json
from collections import Counter, defaultdict
from collect import ROOT, FIELDS

places, mapping = json.load(open('mapping.json'))
blocks = json.load(open('layer4.json'))
providers = json.load(open('layer7.json'))
den = {r['GEOID']: r['TotalBSLs'] for r in blocks}
assert len(den)==len(blocks)==len(mapping) and den.keys()==mapping.keys()
seen = set()
counts = Counter()
by_block = defaultdict(list)
for r in providers:
    b, name, frn, tech, n = (r[f] for f in FIELDS[7].split(','))
    assert tech in (40,50) and 0 < n <= den[b] and frn and name
    assert (b,frn,tech) not in seen
    seen.add((b,frn,tech))
    by_block[b,tech].append(n)
    counts[mapping[b],frn,name,tech] += n

totals = defaultdict(Counter)
for r in blocks:
    b = r['GEOID']
    t = totals[mapping[b]]
    t['blocks'] += 1
    if den[b] is None:
        t['null_blocks'] += 1
    else:
        t['bsl'] += den[b]
    prev = '_6monthPrevious'
    tiers = [r[x+'BSLs'+prev] for x in ('Served','Underserved','Unserved')]
    assert all(x is None for x in tiers) or None not in tiers
    t['prior_bsl'] += sum(x or 0 for x in tiers)
    for tech, label in [(40,'Cable'),(50,'Fiber')]:
        ns = by_block[b,tech]
        served = r['ServedBSLs'+label]
        under = r['UnderservedBSLs'+label]
        assert (served is None)==(under is None)==(den[b] is None)
        low, high = max(ns,default=0), min(den[b] or 0,sum(ns))
        assert (served or 0)+(under or 0)<=high, (b,label,r,ns)
        t[label+'_100'] += served or 0
        t[label+'_25'] += (served or 0)+(under or 0)
        t[label+'_min'] += max(low,(served or 0)+(under or 0))
        t[label+'_max'] += high
        t[label+'_prior100'] += r['ServedBSLs'+label+prev] or 0

with (ROOT/'providers.csv').open('w') as out:
    w = csv.writer(out,lineterminator='\n')
    w.writerow(['geoid','place','frn','provider','code','locations'])
    for (k,frn,name,tech),n in sorted(counts.items()):
        w.writerow([k,places[k],frn,name,tech,n])
with (ROOT/'coverage.csv').open('w') as out:
    w = csv.writer(out,lineterminator='\n')
    fields = sorted(set().union(*totals.values()))
    w.writerow(['geoid','place',*fields])
    for k,name in places.items():
        w.writerow([k,name,*[totals[k][f] for f in fields]])
