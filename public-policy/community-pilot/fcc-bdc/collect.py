"""Run from an empty cache directory. The Esri latest layer rolls forward."""
import csv
import json
import time
import zipfile
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
ITEM = "https://www.arcgis.com/sharing/rest/content/items/e1343efcefc344709057260ee57290a0?f=json"
PL = "https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171"
FIELDS = {4: "GEOID,TotalBSLs,ServedBSLsFiber,ServedBSLsCable,UnderservedBSLsFiber,UnderservedBSLsCable,ServedBSLsFiber_6monthPrevious,ServedBSLsCable_6monthPrevious,ServedBSLs_6monthPrevious,UnderservedBSLs_6monthPrevious,UnservedBSLs_6monthPrevious",
          7: "GEOID,ProviderName,FRN,Technology,TotalBSLs"}


def blocks():
    places = {}
    result = {}
    for state, full in [('oh','Ohio'),('me','Maine')]:
        path = Path(state+'.zip')
        if not path.exists():
            path.write_bytes(urlopen(f'{PL}/{full}/{state}2020.pl.zip').read())
        names = {v['place'] for v in csv.DictReader(open(ROOT.parent/'votes.csv')) if v['state']==state.upper()}
        level = '160' if state=='oh' else '060'
        with zipfile.ZipFile(path).open(state+'geo2020.pl') as src:
            for line in src:
                r = line.decode('latin1').split('|')
                if r[2]==level and r[86] in names:
                    assert r[87].endswith((' city',' village') if state=='oh' else ' town')
                    places[r[9]] = r[86]
                if r[2]=='750':
                    key = r[12]+r[29] if state=='oh' else r[12]+r[14]+r[17]
                    if key in places:
                        result[r[9]] = key
    assert len(places)==len(set(places.values()))==19 and set(result.values())==set(places)
    return places, result


def fetch(url, layer, ids):
    where = 'GEOID IN (' + ','.join("'"+x+"'" for x in ids) + ')'
    if layer==7:
        where += ' AND Technology IN (40,50)'
    query = urlencode(dict(where=where, outFields=FIELDS[layer], returnGeometry='false', f='json'))
    for attempt in range(4):
        try:
            with urlopen(f'{url}/{layer}/query?{query}', timeout=55) as response:
                d = json.load(response)
            if 'error' in d:
                raise ValueError(d['error'])
            assert not d.get('exceededTransferLimit')
            rows = [x['attributes'] for x in d['features']]
            assert all(x['GEOID'] in ids for x in rows)
            return rows
        except OSError:
            if attempt==3:
                raise
            time.sleep(2**attempt)


def main():
    places, mapping = blocks()
    print(len(mapping),places,flush=True)
    meta = json.load(urlopen(ITEM))
    assert 'June 2026' in meta['title']
    Path('mapping.json').write_text(json.dumps([places,mapping]))
    keys = sorted(mapping)
    for layer in (4,7):
        rows = []
        for i in range(0,len(keys),60):
            cache = Path(f'{layer}-{i}.json')
            ids = keys[i:i+60]
            if not cache.exists():
                cache.write_text(json.dumps([ids,fetch(meta['url'],layer,ids)]))
            matched, batch = json.loads(cache.read_text())
            assert ids==matched
            rows.extend(batch)
        print(layer,len(rows),flush=True)
        Path(f'layer{layer}.json').write_text(json.dumps(rows))
    assert meta['modified']==json.load(urlopen(ITEM))['modified']


if __name__=='__main__':
    main()
