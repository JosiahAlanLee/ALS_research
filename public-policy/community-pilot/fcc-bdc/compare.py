"""Offline deterministic comparison. Use --packet for a bounded model review."""
import sys
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
from analyze import rho, permutation, read


def load():
    coverage = read('fcc-bdc/coverage.csv')
    providers = read('fcc-bdc/providers.csv')
    rows = read('votes.csv')
    assert len(rows)==len(coverage)==len({r['place'] for r in rows})==19
    assert sum(int(c['blocks']) for c in coverage)==3997
    assert sum(int(c['bsl']) for c in coverage)==76116
    for r in rows:
        c, = [c for c in coverage if c['place']==r['place']]
        assert c['geoid'].startswith({'OH':'39','ME':'23'}[r['state']])
        n = int(c['bsl'])
        r['support'] = int(r['yes'])/(int(r['yes'])+int(r['no']))
        r['listing'] = float(r['fiber_pct'])
        r['spectrum'] = r['fiber_provider']=='Spectrum'
        if r['alternate_fiber_pct']:
            r['alternate'] = float(r['alternate_fiber_pct'])
        p = [x for x in providers if x['geoid']==c['geoid']]
        a = {(x['frn'],x['code']):int(x['locations']) for x in p}
        assert len(a)==len(p) and all(0<v<=n for v in a.values())
        for label in ['Fiber','Cable']:
            assert 0<=int(c[label+'_100'])<=int(c[label+'_25'])<=int(c[label+'_min'])<=int(c[label+'_max'])<=n
            r[label] = 100*int(c[label+'_100'])/n
            r['prior'+label] = 100*int(c[label+'_prior100'])/int(c['prior_bsl'])
        charter = '0025646373'
        for tech in ('40','50'):
            r[tech] = 100*a.get((charter,tech),0)/n
        others = max([0]+[100*v/n for (frn,t),v in a.items() if t=='50' and frn!=charter])
        r['largest'] = max(others,r['50'])
        r['swap'] = max(others,r['40'])
        r['repair'] = r['largest'] if r['spectrum'] else r['listing']
        r['two'] = r['alternate'] if r['place'] in ('Pataskala','Hubbard') else r['listing']
    return rows


def main():
    rows = load()
    spec = [r for r in rows if r['spectrum']]
    errs = {t:[abs(r[t]-r['listing']) for r in spec] for t in ('40','50')}
    closer = sum(a<b for a,b in zip(errs['40'],errs['50']))
    oh = [r for r in rows if r['state']=='OH']
    me = [r for r in rows if r['state']=='ME']
    pre = [r for r in oh if r['listing_month']<'2026-11']
    groups = [('OH matched',pre),('OH all',oh),('ME pauses',[r for r in me if r['place']!='North Berwick']),('ME all',me)]
    assert list(map(lambda g:len(g[1]),groups))==[10,11,7,8]
    print(f"Among {len(spec)} Spectrum listings, {closer} are closer to code 40 than 50. "
          f"Median absolute gaps are {median(errs['40']):.1f} and {median(errs['50']):.1f} percentage points. "
          f"{sum(x<=5 for x in errs['40'])} are within five points of cable.")
    if '--packet' in sys.argv:
        brown = next(r for r in rows if r['place']=='Brownfield')
        print(f"Ohio matched original {rho(pre,'listing'):+.3f}, alternate {rho(pre,'alternate'):+.3f}.")
        print(f"Brownfield listing {brown['listing']}%, cable {brown['40']:.2f}%, Spectrum FTTP {brown['50']:.2f}%.")
        print('Esri June 2026 BDC, all BSLs on 2020 Census boundaries. 40 cable/coax incl HFC, 50 FTTP. '
              'Vote outcome is restriction yes share.')
        for group,s in groups:
            print(group, 'SIGN_FLIP' if rho(s,'largest')*rho(s,'swap')<0 else 'NO_FLIP', 'rho', ' '.join(f'{key}={rho(s,key):+.3f}' for key in ('largest','Fiber','swap')))
        print('largest = largest code 50 FRN, Fiber = any 100/20 low-latency FTTP, swap = substitute Charter cable for its FTTP before ranking. Different dates and denominators.')
        return
    print('\nAll values below are percentages. Spectrum columns show that provider even where another provider led the listing.\n')
    print('| Place | Listed | Spectrum cable | Spectrum FTTP | Largest FTTP | Any FTTP 100/20 | Any cable 100/20 | Yes |')
    print('|---|---:|---:|---:|---:|---:|---:|---:|')
    for r in rows:
        vals = [r[k] for k in ('listing','40','50','largest','Fiber','Cable')]+[100*r['support']]
        print('| '+r['place']+' | '+' | '.join(f'{v:.2f}' for v in vals)+' |')
    print('\n## Spearman correlations with support for restrictions\n')
    print('| Sample | n | Measure | rho | Leave one out | Exact p |')
    print('|---|---:|---|---:|---|---:|')
    for group,s in groups:
        keys = ['largest','Fiber','Cable','priorFiber','priorCable','swap']
        if s is pre:
            keys += ['listing','alternate','repair','two']
        for key in keys:
            loo = [rho(s[:i]+s[i+1:],key) for i in range(len(s))]
            print(f'| {group} | {len(s)} | {key} | {rho(s,key):+.3f} | {min(loo):+.3f} to {max(loo):+.3f} | {permutation(s,key):.4f} |')


if __name__=='__main__':
    main()
