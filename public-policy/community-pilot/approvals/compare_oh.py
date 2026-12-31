"""Rebuild descriptive Ohio comparisons offline with Python 3.11+."""
import csv
import sys
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent

def rows(file):
    with (ROOT/file).open() as stream:
        return list(csv.DictReader(stream))

events = rows('events.csv')
data = rows('ohio.csv')
base = [r for r in rows('../votes.csv') if r['state']=='OH']
old = {r['place']:r for r in rows('../fcc-bdc/coverage.csv')}
places = {r['place']:r for r in data}
ballot = {r['place'] for r in base}
land, aid, overlap = [{r['place'] for r in events if r['kind']==k} for k in ('land','incentive','overlap')]
assert len(data)==len(places)==15 and len(ballot)==11
assert len(land)==len(aid)==2 and overlap=={'Piqua'}<=ballot
assert ballot | land | aid == places.keys()
for name,r in places.items():
    if name in ballot:
        for key,previous in [('geoid','geoid'),('total_2026','bsl'),('fiber_2026','Fiber_100'),('cable_2026','Cable_100')]:
            assert r[key]==old[name][previous]
    for year in ['2025','2026']:
        assert 0<int(r['total_'+year])
        for tech in ['fiber','cable']:
            assert 0<=int(r[tech+'_'+year])<=int(r['total_'+year])

def pct(name,tech,year):
    r = places[name]
    return 100*int(r[tech+'_'+year])/int(r['total_'+year])

def summary(group):
    return [median(pct(n,t,y) for n in group) for y in ['2025','2026'] for t in ['fiber','cable']]

packet = '--packet' in sys.argv
if packet:
    print('Ohio descriptive sample. Median % of serviceable locations with low latency 100/20 Mbps by technology. June 2025 fiber,cable then June 2026 fiber,cable. Officials and voters decide different questions. Piqua also approved a utility franchise. No inference test.')
else:
    print('# Ohio coverage by type of decision\n')
    print('Municipality medians in percent. Each column uses June data. The last two rows are sensitivity comparisons.\n')
    print('| Group | n | 2025 FTTP | 2025 cable | 2026 FTTP | 2026 cable |')
    print('|---|---:|---:|---:|---:|---:|')
for label,group in [('Voter restrictions',ballot),('Planning approvals',land),('Tax agreements',aid),('Combined official actions',land|aid),('Voter restrictions excluding Piqua',ballot-overlap)]:
    print('|',label,'|',len(group),'|',' | '.join(f'{x:.2f}' for x in summary(group)),'|')
if not packet:
    print('\n| Place | Decision | 2025 FTTP | 2025 cable | 2026 FTTP | 2026 cable |')
    print('|---|---|---:|---:|---:|---:|')
    for n in sorted(places):
        kind = 'planning' if n in land else 'incentive' if n in aid else 'restriction'
        print('|',n,'|',kind,'|',' | '.join(f'{x:.2f}' for x in summary({n})),'|')
