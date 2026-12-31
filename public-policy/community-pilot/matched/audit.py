"""Produce the match audit without network access. Python 3.11+."""
import csv
import json
from decimal import Decimal
from itertools import product
from pathlib import Path

root = Path(__file__).resolve().parent

def read(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f))

rows = read('decisions.csv')
events = {r['id']: r for r in rows}
assert len(events) == len(rows) == 11
for r in rows:
    assert (not r['mw_low']) == (not r['mw_high']) == (r['mw_basis']=='unknown')
    if r['mw_low']:
        assert 0 < float(r['mw_low']) <= float(r['mw_high'])

def failures(a,b,limit):
    # Symmetric ratio. Both ends of an uncertain range must qualify.
    out = []
    for key in ['body','stage','local_property_tax','baseline']:
        if 'unknown' in (a[key],b[key]) or a[key]!=b[key]:
            out.append(key)
    if abs(int(a['month'][:4])*12+int(a['month'][5:])-int(b['month'][:4])*12-int(b['month'][5:]))>12:
        out.append('time')
    for label,cols in [('area',['acres']),('MW',['mw_low','mw_high'])]:
        if label=='MW' and (a['mw_basis']!='facility' or b['mw_basis']!='facility'):
            out.append('MW basis or missing')
            continue
        values = [float(r[k]) for r in (a,b) for k in cols]
        if max(values)>limit*min(values):
            out.append(label)
    return out

ohio = {r['place']:r for r in read('../approvals/ohio.csv')}
m = json.loads((root/'massillon.json').read_text())
ohio['Massillon'] = dict(total_2026=m['TotalBSLs'],fiber_2026=m['ServedBSLsFiber'],cable_2026=m['ServedBSLsCable'])
pool = [r for r in rows if r['place'] in ohio and r['result'] in ('approve','deny')]
pairs = list(product([r for r in pool if r['result']=='approve'],[r for r in pool if r['result']=='deny']))
assert len(pairs)==4
print('# Decision audit\n\n## Ohio cross-project screen\n')
print('| Approval | Denial | Failed or missing at 1.25× | Failed or missing at 3× |')
print('|---|---|---|---|')
for a,b in pairs:
    print('|',a['place'],'|',b['place'],'|',*[' '.join([', '.join(failures(a,b,k)) or 'pass','|']) for k in (1.25,3)])
print('\n## Same-project comparisons\n')
print('| Project | Earlier | Later | Same body and stage |')
print('|---|---|---|---|')
for project in sorted({r['project'] for r in rows}):
    group = sorted([r for r in rows if r['project']==project],key=lambda r:r['month'])
    if len(group)==1:
        continue
    a,b = group
    same = all(a[k]==b[k] for k in ['body','stage'])
    print('|',project,'|',a['id'],a['result'],'|',b['id'],b['result'],'|',same,'|')
print('\n## June 2026 municipal coverage at 100/20 Mbps\n')
print('| City | FTTP | Cable |')
print('|---|---:|---:|')
for name in sorted({r['place'] for r in pool}):
    c = ohio[name]
    pct = [100*int(c[k+'_2026'])/int(c['total_2026']) for k in ('fiber','cable')]
    assert all(0<=x<=100 for x in pct)
    print(f'| {name} | {pct[0]:.2f}% | {pct[1]:.2f}% |')
money = read('money.csv')
assert len({(r['entity'],r['start'],r['end']) for r in money})==len(money)==4
print('\n## Separate financial measures\n')
for kind in ['independent','policy_announcement']:
    subset = [r for r in money if r['category']==kind]
    if kind=='independent':
        assert {r['identifier'] for r in subset}=={'C00928374','C00928390'}
        assert {r['end'] for r in subset}=={'2026-11-23'}
    print(f"- {kind} USD {sum(Decimal(r['usd']) for r in subset):,.2f}")

bill = Decimal('500000000')
old_min = bill * Decimal('0.01')
new_max = bill * Decimal('0.07') * Decimal('0.01')
assert old_min == 5000000 and new_max == 350000
print('\n## Indiana illustrative annual electricity component\n')
print(f'At USD {bill:,.0f} of fully exempt purchases, the earlier minimum was USD {old_min:,.0f} and the enacted ceiling is USD {new_max:,.0f}.')
