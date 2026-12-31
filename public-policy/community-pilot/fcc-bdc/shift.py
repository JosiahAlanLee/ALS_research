"""Exact paired sensitivity statistic on the ten original Ohio places."""
from itertools import permutations
from math import factorial
from compare import load, rho
from analyze import ranks

s = [r for r in load() if r['state']=='OH' and r['listing_month']<'2026-11']
n = len(s)
def order(key):
    a = ranks([r[key] for r in s])
    assert sorted(a)==list(range(1,n+1))
    return list(map(int,a))

x,z,y = map(order,['largest','swap','support'])
# Both sets of predictor ranks have the same mean and variance.
d = [b-a for a,b in zip(x,z)]
def score(p):
    return sum(a*b for a,b in zip(d,p))

delta = score(y)*12/(n*(n*n-1))
assert abs(delta-(rho(s,'swap')-rho(s,'largest')))<1e-12
cutoff = abs(score(y))
hits = sum(abs(score(p))>=cutoff for p in permutations(y))
print(f'Change in rho {delta:+.4f}, {hits}/{factorial(n)} absolute shifts at least as large, p={hits/factorial(n):.4f}')
