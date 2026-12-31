"""Check the frozen comparison and its model packet independently of narrative output."""
import subprocess
import sys
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from compare import load, rho, permutation

script = Path(__file__).with_name('compare.py')
def run(*args):
    return subprocess.check_output([sys.executable,'-B',str(script),*args],text=True)

rows = load()
oh = [r for r in rows if r['state']=='OH' and r['place']!='Upper Sandusky']
# Independent rank-difference identity for untied samples.
def rankcheck(group,key):
    xs = [r[key] for r in group]
    ys = [r['support'] for r in group]
    n = len(xs)
    assert len(set(xs))==len(set(ys))==n
    d2 = sum((sorted(xs).index(x)-sorted(ys).index(y))**2 for x,y in zip(xs,ys))
    return 1-Fraction(6*d2,n*(n*n-1))

for key in ['largest','Fiber','swap']:
    assert abs(float(rankcheck(oh,key))-rho(oh,key))<1e-12
assert rankcheck(oh,'largest')<0<rankcheck(oh,'swap')
me = [r for r in rows if r['state']=='ME' and r['place']!='North Berwick']
observed = abs(rankcheck(me,'Fiber'))
xs = [r['Fiber'] for r in me]
hits = sum(abs(rankcheck([dict(r,Fiber=x) for r,x in zip(me,order)],'Fiber'))>=observed
           for order in permutations(xs))
assert abs(hits/5040-permutation(me,'Fiber'))<1e-12
packet = run('--packet')
assert len(packet.encode())<1320 and 'OH matched SIGN_FLIP' in packet and 'ME pauses NO_FLIP' in packet
assert run()==script.with_name('results.md').read_text()
print('Verified ranks, Maine exact p, review packet and results.')
