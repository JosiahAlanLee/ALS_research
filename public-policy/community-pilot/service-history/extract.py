"""Run with Python 3 and openpyxl. Supply a cache directory outside this repo."""
import csv
import io
import json
from pathlib import Path
import sys
import urllib.request
import zipfile
import openpyxl

root = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(exist_ok=True)
urls = json.loads((root / "sources.json").read_text())


def source(key):
    path = cache / key
    if not path.exists():
        request = urllib.request.Request(urls[key], headers={
            "User-Agent": "ALS-Research-Tracker/1.1 (+https://github.com/JosiahAlanLee/ALS_research)"
        })
        with urllib.request.urlopen(request, timeout=100) as response:
            path.write_bytes(response.read())
    return path.read_bytes()


def sheet(data, name=None):
    book = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    return (book[name] if name else book.worksheets[0]).values


def save(name, header, rows):
    with (root / name).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


with (root.parent / "votes.csv").open() as f:
    places = [(r["state"], r["place"]) for r in csv.DictReader(f)]
data = {(s, p.upper()): {} for s, p in places}
for year, index in [(21, 2), (23, 8)]:
    for r in sheet(source(f"m{year}")):
        key = ("ME", str(r[1]).strip().upper())
        if key in data:
            assert year not in data[key]
            data[key][year] = r[index:index+2]

fcc = json.loads(source("fccagg"))
assert len(fcc) < 5000
phone = {
    "Availability (including rural call completion)": "phone_availability",
    "Equipment": "phone_equipment",
    "Interference (including signal jammers)": "phone_interference",
    "Billing": "phone_billing",
    "Cramming (unauthorized charges on your phone bill)": "phone_cramming",
    "Number Portability (keeping your number if you change providers)": "phone_portability",
    "Privacy": "phone_privacy",
    "Unwanted Calls": "phone_unwanted",
    "Junk Faxes": "phone_faxes",
}
for r in fcc:
    key = (r["state"], r["upper_city"])
    if r["issue_type"] == "Phone" and key in data:
        data[key][phone[r["issue"]]] = int(r["count"])
    if r["issue_type"] == "Internet" and (r["state"], r["upper_city"]) in data:
        data[r["state"], r["upper_city"]][r["issue"]] = int(r["count"])
for r in json.loads(source("cafagg")):
    key = (r["deployment_state"], r["upper_deployment_city"])
    if key in data:
        data[key][r["fund_type"]] = int(r["sum_locations_deployed"])

rows = []
for s, p in places:
    d = data[s, p.upper()]
    counts = [d.get(i, 0) for i in ("Availability", "Speed", "Billing", "Equipment", "Privacy", "Interference")]
    funds = [d.get(i) for i in ("CAF II", "CAF II Auc", "CAF-BLS", "ACAM")]
    ballots = [*d[21], *d[23]] if s == "ME" else [None]*4
    rows.append([s, p, *counts, *funds, *ballots, *(d.get(k, 0) for k in phone.values())])
save("places.csv", "state place availability speed billing equipment privacy interference caf_ii caf_ii_auction caf_bls acam q1_2021_yes q1_2021_no q3_2023_yes q3_2023_no " + " ".join(phone.values()), rows)

rows = []
for year in (2020, 2021, 2024, 2025):
    archive = zipfile.ZipFile(io.BytesIO(source(f"eia{year}")))
    sales = {}
    for r in sheet(archive.read(f"Sales_Ult_Cust_{year}.xlsx"), "States"):
        if r[4] == "Bundled" and r[6] in ("ME", "OH", "CA") and isinstance(r[10], (int, float)) and r[10]:
            sales[r[6], r[1]] = round(100*r[9]/r[10], 3)
    for r in sheet(archive.read(f"Reliability_{year}.xlsx")):
        if ((r[3] == "CA" and year <= 2021 and r[1] in (11208, 14328, 17609))
                or (r[3] in ("OH", "ME") and year >= 2021 and r[1] in
                    (3266, 3542, 4922, 13998, 14006, 15095, 18997))):
            rows.append([r[3], r[1], r[2], year, r[5], r[8], r[6], sales.get((r[3], r[1]))])
save("electricity.csv", "state id utility year ieee_minutes minutes_without_major_days ieee_frequency bundled_residential_cents_kwh", sorted(rows))
