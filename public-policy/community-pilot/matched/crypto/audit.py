"""Check published aggregates or rebuild from local FEC files. Python 3.11+."""
import csv
import hashlib
import sys
import zipfile
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
CANDIDATES = "H8NY15148 S4VT00033 S2MA00170 H2TX35144 H4MA03022 H8MI13250 H4NJ12149 H6AZ07121 H0AL07086 H8IL04134 H2NY10308 H6TN09068 H8IN07184 H4CA12055 H6NJ11286 H4AZ03109 H2OR04095 H2MA09072 H2PA17103 H2NY00010".split()
FOCUS = set(CANDIDATES[:3])
PAC = set("""C00781229 C00821090 C00801514 C00809020 C00788679 C00804187 C00804732
C00816892 C00804179 C00824896 C00835959 C00836221 C00848440 C00875856 C00876631
C00871582 C00873356 C00893883 C00905257 C00916114 C00922229 C00928374 C00928390
C00930503 C30003586 C90023672 C00811166 C00779819 C00918722 C00707356""".split())
FORMS = "1592087 1614564 1620252 1624369 1800983 1804984 1812142 1812771 1825041 1841072 1854461 1859846 1875300".split()


def write(name, header, rows):
    with (HERE / name).open('w', newline='', encoding='utf8') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(header.split())
        out.writerows(sorted(rows))


def read(name):
    with (HERE / name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def rebuild(root):
    manifest, counts, forms, individual = [], [], [], []
    def bulk(name):
        path = root / name
        with path.open('rb') as f:
            digest = hashlib.file_digest(f, 'sha256').hexdigest()
        manifest.append((name, digest))
        with zipfile.ZipFile(path) as z, z.open(z.namelist()[0]) as stream:
            for line in stream:
                yield line.decode('latin1').rstrip('\r\n').split('|')

    cn = {r[0]: (r[1], r[9]) for r in bulk('cn26.zip') if r[0] in CANDIDATES}
    assert len(cn) == len(CANDIDATES)
    committees = {v[1]:k for k,v in cn.items()}
    assert len(committees) == len(cn)
    cm, matches = {}, set()
    for year in ('2022','2024','2026'):
        yy = year[-2:]
        cm.update({r[0]: r[1] for r in bulk(f'cm{yy}.zip') if r[0] in PAC})
        for r in bulk(f'pas2{yy}.zip'):
            if r[0] in PAC and (r[16] in cn or r[15] in committees):
                matches.add((r[18],r[17]))
        data = (root / 'cry' / (year + '.valid')).read_text().splitlines()
        assert data[-1] == 'crc-checked ' + year
        manifest.append((f'indiv{yy}.zip',data[0].split()[2]))
        for line in data[1:-1]:
            if line.startswith('count '):
                _, y, cid, committee, n = line.split()
                assert y == year and committees[committee] == cid
                counts.append((year,cid,cn[cid][0],committee,n))
                continue
            committee,code,name,org,date,amount,tx,filing,memo,_,_ = line.split('|')
            cid = committees[committee]
            # Only publish selected public figures, never broad name hits or addresses.
            if (name in ('BANKMAN-FRIED, SAMUEL','SINGH, NISHAD','SINGH, NISHAD T.',
                         'BANKMAN-FRIED, GABRIEL','WINKLEVOSS, CAMERON','WINKLEVOSS, TYLER')
                    or (name == 'ARMSTRONG, BRIAN' and org == 'COINBASE')
                    or (name == 'GARLINGHOUSE, BRAD' and org == 'RIPPLE')):
                individual.append((committee,cid,name,date,code,amount,memo,filing,tx))
    assert set(cm)==PAC, PAC-set(cm)
    write('committees.csv','committee name',cm.items())
    seen = set()
    for f in FORMS:
        raw = (root / 'cry' / (f+'.fec')).read_bytes()
        manifest.append((f+'.fec',hashlib.sha256(raw).hexdigest()))
        for line in raw.decode('latin1').split('\n'):
            r = line.rstrip('\r').split('\x1c')
            if r[0] == 'SE' and not r[42] and r[27] in set(cn) | {'S4MA00358'}:
                cid, kind = r[27], r[26]
            elif r[0] == 'SB23' and r[24] in committees:
                cid, kind = committees[r[24]], 'contribution'
            elif r[0].startswith('SA') and (r[6] in ('Fairshake','Ripple Labs Inc','GMI PAC, Inc.')
                                           or r[7] in ('Bankman-Fried','Winklevoss')):
                cid, kind = r[6] or r[8]+' '+r[7], 'source'
            else:
                continue
            if kind != 'source' and cid != 'S4MA00358':
                seen.add((f,r[2]))
            forms.append((r[1],cid,kind,r[19],r[20],f,r[2]))
    assert matches == seen, matches ^ seen
    write('forms.csv','committee counterparty_or_candidate kind date usd filing transaction',forms)
    write('individual.csv','committee candidate donor date_mmddyyyy code usd memo filing transaction',individual)
    write('coverage.csv','cycle candidate name principal_committee rows',counts)
    write('files.csv','file sha256',manifest)


def check():
    counts, rows = read('coverage.csv'), read('forms.csv')
    assert len(counts)==60 and sum(int(r['rows']) for r in counts)==1541735
    assert sum(int(r['rows']) for r in counts if r['candidate'] in FOCUS)==1380995
    totals = Counter()
    assert len({(r['filing'],r['transaction']) for r in rows})==len(rows)
    for r in rows:
        if r['kind'] != 'source':
            totals[r['counterparty_or_candidate'],r['kind']] += D(r['usd'])
    assert totals == {('S2MA00170','O'):D('407982.62'),('S4MA00358','S'):D('1703292.79'),
                      ('H8IL04134','S'):D('199854.76'),('H8IL04134','contribution'):1000,
                      ('H2OR04095','S'):D('541892.08'),('H4AZ03109','S'):1367647,
                      ('H2NY10308','S'):150853,('H4CA12055','S'):D('108545.79')}, totals
    indiv = read('individual.csv')
    assert not any(r['candidate'] in FOCUS for r in indiv)
    assert sorted((r['code'],r['usd']) for r in indiv if r['candidate']=='H4CA12055'
                  and r['donor']=='BANKMAN-FRIED, SAMUEL') == [('15','2900'),('22Y','2900')]
    print('Checked 20 principal committees, 3 cycles,',len(rows),'selected form rows,',
          len(indiv),'selected individual records.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O')
    if len(sys.argv) == 2:
        rebuild(Path(sys.argv[1]))
    check()
