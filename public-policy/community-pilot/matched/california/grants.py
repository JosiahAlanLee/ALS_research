"""Read selected IRS public XML files directly from the five bulk ZIPs."""
import hashlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from audit import read, write

RETURNS = {
    '202611899349301526': '07A', '202642369349300764': '08A',
    '202623219349302467': '11A', '202623209349331287': '11A',
    '202633209349331958': '11B', '202603159349305595': '11C',
}


def build(directory):
    rows = []
    for obj, batch in RETURNS.items():
        raw = subprocess.check_output(['unzip', '-p', directory / (batch+'.zip'), '*'+obj+'*'])
        t = ET.fromstring(raw)
        for node in t.iter():
            node.tag = node.tag.split('}')[-1]
        ein = t.findtext('.//Filer/EIN')
        def add(schedule, counterparty, amount):
            rows.append([ein, t.findtext('.//TaxPeriodEndDt'), schedule, counterparty, amount, obj,
                         hashlib.sha256(raw).hexdigest(),
                         'https://apps.irs.gov/pub/epostcard/990/xml/2026/2026_TEOS_XML_'+batch+'.zip'])
        for a in t.findall('.//RecipientTable'):
            if a.findtext('RecipientEIN') in {'920861538','994513850','881751310','352880137','464501717'}:
                add('I', a.findtext('RecipientEIN'), a.findtext('CashGrantAmt'))
        for a in t.findall('.//ContractorCompensationGrp'):
            if a.findtext('.//BusinessNameLine1Txt') == 'Center For Applied Rationality':
                add('VII-B','453100226',a.findtext('CompensationAmt'))
        for a in t.findall('.//TransactionsRelatedOrgGrp'):
            party = {'SECURE AI PROJECT':'332394289','FOUNDATION FOR SECURE AI INC':'393470913'}.get(
                a.findtext('.//BusinessNameLine1Txt'))
            if party:
                add('R-'+a.findtext('TransactionTypeTxt').upper(),party,a.findtext('InvolvedAmt'))
        for a in t.findall('.//Section527PoliticalOrgGrp'):
            add('C-527',a.findtext('EIN'),a.findtext('PaidInternalFundsAmt'))
    write('grants','ein end schedule counterparty_ein usd object sha256 archive',rows)


def check():
    rows = read('grants')
    assert {r['object'] for r in rows} == set(RETURNS)
    amounts = {(r['ein'],r['schedule'],r['counterparty_ein']):int(r['usd']) for r in rows}
    assert len(amounts) == len(rows)
    assert amounts['453100226','I','920861538'] == 77448
    assert amounts['920861538','VII-B','453100226'] == 752501
    assert amounts['883668801','I','920861538'] == 128278
    assert amounts['332394289','R-O','393470913'] == amounts['393470913','R-O','332394289'] == 418128
    assert amounts['332394289','R-Q','393470913'] == amounts['393470913','R-P','332394289'] == 300993
    assert amounts['332555295','C-527','464501717'] == amounts['332555295','I','464501717'] == 22500
    print('Cross-checked',len(rows),'disclosures from six returns')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        sys.exit('python3 -B grants.py [IRS-directory] without optimization')
    if len(sys.argv) == 2:
        build(Path(sys.argv[1]))
    check()
