import sys, subprocess, tempfile, zipfile, re, hashlib
from pathlib import Path
from collections import Counter
ids = b'H8NY15148 S4VT00033 S2MA00170 H2TX35144 H4MA03022 H8MI13250 H4NJ12149 H6AZ07121 H0AL07086 H8IL04134 H2NY10308 H6TN09068 H8IN07184 H4CA12055 H6NJ11286 H4AZ03109 H2OR04095 H2MA09072 H2PA17103 H2NY00010'.split()
root = Path(sys.argv[1])
year = sys.argv[2]
with zipfile.ZipFile(root/'cn26.zip') as z:
    can = {a[0]:a[9] for a in (r.split(b'|') for r in z.read(z.namelist()[0]).splitlines()) if a[0] in ids}
assert len(can)==len(ids)
names = re.compile(rb'BANKMAN[ -]FRIED|SINGH, NISHAD|SALAME, RYAN|BUTERIN|WINKLEVOSS|ARMSTRONG, BRIAN|LARSEN, CHRIS\b|GARLINGHOUSE|YUDKOWSKY|MOSKOVITZ, DUSTIN|TUNA, CARI|TALLINN, JAAN|HABRYKA|TEGMARK|SOARES, NATE|MACASKILL, WILL|KARNOFSKY|KOKOTAJLO|MCCALEB, JED|EHR(S|A)AM, FRED|POWELL, JESSE|ELLISON, CAROLINE|MURPHY, JAMES|POTTER, PHILIP')
employers = re.compile(rb'COINBASE|\bFTX\b|RIPPLE LABS|ALAMEDA RESEARCH|^METR$|MACHINE INTELLIGENCE RESEARCH|FUTURE OF LIFE|LIGHTCONE INFRA|^ENCODE AI|SECURE AI PROJECT|ETHEREUM FOUNDATION|KRAKEN DIGITAL|GEMINI TRUST')
url = f'https://www.fec.gov/files/bulk-downloads/{year}/indiv{year[-2:]}.zip'
with tempfile.TemporaryFile(dir=root) as stream:
    subprocess.run(['curl','-fsSL','--retry','2','--max-time','650',url],stdout=stream,check=True)
    stream.seek(0)
    digest=hashlib.file_digest(stream,'sha256').hexdigest()
    counts=Counter()
    with zipfile.ZipFile(stream) as z:
        item, = [a for a in z.infolist() if a.filename.lower().endswith("itcont.txt")]
        print('source',year,digest,item.file_size,hex(item.CRC),flush=True)
        rows=re.compile(rb'C00(?:'+b'|'.join(c[3:] for c in can.values())+rb')\|[^\n]*')
        carry=b''
        with z.open(item) as src:
            while chunk:=src.read(8*1024**2):
                block,carry=(carry+chunk).rsplit(b'\n',1)
                for m in rows.finditer(block):
                    if m.start() and block[m.start()-1]!=10: continue
                    row=m.group()
                    a=row.rstrip(b'\r').upper().split(b'|')
                    assert len(a)==21,len(a)
                    counts[a[0]]+=1
                    if names.search(a[7]) or employers.search(a[11]) or re.search(rb'BITCOIN|CRYPTOCURRENCY|ETHEREUM',a[19]):
                        print(b'|'.join(a[i] for i in (0,5,7,11,13,14,16,17,18,19,20)).decode('latin1'))
        assert not rows.match(carry)
    for candidate,committee in sorted(can.items()):
        print('count',year,candidate.decode(),committee.decode(),counts[committee])
    print('crc-checked',year)
