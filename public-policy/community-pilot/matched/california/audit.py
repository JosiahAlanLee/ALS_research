"""Rebuild selected official disclosures, or run checks on the public ledgers."""
import csv
import re
import sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

BASE = Path(__file__).resolve().parent


def write(name, header, rows):
    with (BASE / (name + '.csv')).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(sorted(rows))


def read(name):
    with (BASE / (name + '.csv')).open() as f:
        return list(csv.DictReader(f))


def tsv(path):
    with path.open(encoding='latin1') as f:
        next(f)
        for line in f:
            yield line.rstrip('\r\n').split('\t')


def latest(path, ids):
    result = {}
    for r in tsv(path):
        if r[0] in ids and (r[0] not in result or int(result[r[0]][1]) < int(r[1])):
            result[r[0]] = r
    return result


def date(s):
    m, d, y = s.split()[0].split('/')
    return f'{y}-{int(m):02}-{int(d):02}'


def build(src):
    pattern = (BASE / 'extract.sh').read_text().split("pattern='")[1].split("'")[0]
    names = re.compile(r'\b(' + pattern + r')\b', re.I)
    sf = []
    counts = Counter()
    for year in range(2023, 2027):
        with (src / f'{year}.csv').open() as f:
            for r in csv.DictReader(f):
                counts[year] += 1
                for field in ('transaction_last_name', 'filer_name', 'intermediary_last_name'):
                    if names.search(r[field]):
                        assert field == 'transaction_last_name'
                        sf.append([r['calculated_date'][:10], r['fppc_id'], r['filer_name'],
                                   r[field].split('(')[0].strip(), r['form_type'], r['calculated_amount'],
                                   r['filing_id_number'], r['filing_version'], r['transaction_id'], r['memo_code']])
    print('SF row counts', counts)
    assert sum(counts.values()) == 187447
    write('city', 'date filer committee counterparty schedule usd filing version transaction memo', sf)
    summaries = {(r[0], r[1]): r[5] for r in tsv(src / 'smry.tsv')
                 if (r[4], r[2]) in [('F635', 'ABCD'), ('F645', 'AB')]}
    selected = set((src / 'selected').read_text().split())
    lobby = latest(src / 'CVR_LOBBY_DISCLOSURE.tsv', selected)
    write('lobby', 'through filer organization form period_total filing amendment subjects',
          [(date(r[9]), r[5], r[7], r[3], summaries[r[0], r[1]], r[0], r[1], r[11].strip())
           for r in lobby.values()])
    receipts, expenses = [list(tsv(src / (k + '.all'))) for k in ('RCPT', 'EXPN')]
    covers = latest(src / 'CVR_CAMPAIGN_DISCLOSURE.tsv', {r[0] for r in receipts + expenses})
    cash, route, revisions, sponsor, paid = [], [], [], [], []
    for r in receipts + expenses:
        if r[0] not in covers:
            continue
        c = covers[r[0]]
        fid, form, name = c[4], r[4], r[7].upper()
        incoming = r[3] == 'RCPT'
        amount = r[20 if incoming else 15]
        when = r[18 if incoming else 14]
        ref = [r[0], r[1], form, r[5]]
        if incoming and form == 'C' and r[0] in {'2811196', '2828042', '2851651'}:
            revisions.append([date(when), amount, r[7], r[56], *ref])
        if c[1] != r[1]:
            continue
        if fid == '1415551' and form in ('A', 'D', 'E') and r[0] in {'2640702','2668547','2704164','2724907'}:
            route.append([date(when) if when else '', fid, 'received' if incoming else 'forwarded',
                          amount, *ref])
        if form == 'F461P5' and r[25] == '1415551':
            route.append([date(when), fid, 'donor', amount, *ref])
        if incoming and form == 'A' and r[24] == '1415551' and fid == '1442218':
            route.append([date(when), fid, 'recipient', amount, *ref])
        if fid == '1480805' and form == 'C' and name == 'ENCODE AI CORPORATION':
            sponsor.append([date(when), amount, r[56], r[23], *ref])
        if fid == '1480805' and form == 'D' and date(when).startswith('2026'):
            paid.append([date(when), r[25], r[7], amount, *ref])
        if fid == '1423131' and form == 'E' and name == 'ABUNDANT FUTURE':
            paid.append([date(when), 'C00922229', r[7], amount, *ref])
        if incoming and form == 'A' and c[3] == 'F460' and not r[56] and date(when).startswith('2026'):
            if re.match(r'^(ANTHROPIC\b|PBC, ANTHROPIC|OPENAI\b)', name) or r[24] == '1480805':
                cash.append([date(when), fid, c[6], name.split('(')[0].strip(), amount, r[6], r[24], *ref])
    write('payments', 'date recipient_id recipient usd filing amendment schedule transaction', paid)
    write('state', 'date filer recipient source usd entity source_id filing amendment schedule transaction', cash)
    write('ballot', 'date filer role usd filing amendment schedule transaction', route)
    write('amendments', 'date usd source memo filing amendment schedule transaction', revisions)
    write('sponsor', 'date usd memo description filing amendment schedule transaction', sponsor)


def check():
    city = read('city')
    assert len(city) == 9
    assert sum(D(r['usd']) for r in city if r['schedule'] == 'A') == 1250000
    assert sum(D(r['usd']) for r in city if r['schedule'] == 'E') == D('529.22')
    route = read('ballot')
    groups = [Counter((r['date'], r['usd']) for r in route if r['schedule'] == form and r['role'] == role)
              for form, role in [('F461P5','donor'), ('A','received'), ('D','forwarded'), ('A','recipient')]]
    assert all(g == groups[0] for g in groups) and len(groups[0]) == 5
    assert sum(D(k[1])*v for k, v in groups[0].items()) == 10250000
    assert sum(D(r['usd']) for r in route if r['schedule'] == 'E') == 10250000
    changes = read('amendments')
    old, new = [Counter((r['date'], r['usd']) for r in changes if r['amendment'] == a) for a in '01']
    assert old == new and len(old) == 11
    assert all(r['memo'] == 'X' and 'General Fund' in r['source'] for r in changes if r['amendment'] == '1')
    assert all(r['memo'] == 'X' for r in read('sponsor'))
    totals = Counter()
    for r in read('state'):
        name = 'Encode PAC' if r['source_id'] == '1480805' else 'OpenAI' if 'OPENAI' in r['source'] else 'Anthropic'
        totals[name, r['entity']] += D(r['usd'])
    print('CA schedule A by name and entity', totals)
    pac = Counter((r['recipient_id'],D(r['usd'])) for r in read('payments') if r['schedule']=='D')
    recipient = Counter((r['filer'],D(r['usd'])) for r in read('state') if r['source_id']=='1480805')
    print('Matched by recipient and value', sum((pac & recipient).values()), 'of', sum(pac.values()))
    assert sum(pac.values()) == 28 and sum(n*v for (_,v), n in pac.items()) == 212700
    assert sum(recipient.values()) == 22 and not (recipient - pac)
    assert sum(n*v for (_,v), n in recipient.items()) == 177300
    assert sum(D(v)*n for (_,v), n in old.items()) == D('38519.75')
    print('Only payer', pac - recipient, 'only receiver', recipient - pac)
    assert sum(D(r['usd']) for r in read('state') if r['filer']=='1456428'
               and 'ANTHROPIC' in r['source']) == 0
    assert sum(D(r['usd']) for r in read('payments') if r['recipient_id']=='1456428') == 19600
    assert sum(D(r['usd']) for r in read('payments') if r['recipient_id']=='C00922229') == 500000
    lobby = read('lobby')
    q = [r for r in lobby if r['filer'] == '1479390' and r['through'].startswith('2026')]
    assert len(q) == 3 and all('SB 53 IMPLEMENTATION' in r['subjects'] for r in q)
    assert sum(D(r['period_total']) for r in q) == D('278653.19')
    print('Verified implementation quarters', len(q))


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        sys.exit('python3 audit.py [extract-directory], no -O')
    if len(sys.argv) == 2:
        build(Path(sys.argv[1]))
    check()
