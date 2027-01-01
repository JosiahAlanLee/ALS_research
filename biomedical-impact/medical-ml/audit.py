"""Count agenda slots and unique presenters. No inference about attendance."""
import csv
from collections import Counter
from pathlib import Path

with Path(__file__).with_name("workshops.csv").open(encoding="utf8", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({tuple(r.values()) for r in rows}) == 42
for year, expected in [('2022', (7, 5, 14, 5)), ('2024', (13, 9, 28, 11)), ('both', (20, 14, 42, 16))]:
    all_roles = [r for r in rows if year in ('both', r['agenda'])]
    talks = [r for r in all_roles if r['role'] in ('initial', 'response', 'presenter')]
    unique = {(r['name'], r['sector']) for r in talks}
    a = Counter(r['sector'] for r in talks)
    b = Counter(r['sector'] for r in all_roles)
    assert (len(talks), a['commercial'], len(all_roles), b['commercial']) == expected
    if year == 'both':
        assert len(unique) == 19 and sum(s == 'commercial' for _, s in unique) == 13
    print(year, 'presenter slots', a, 'all named slots', b, 'distinct presenters', len(unique))
