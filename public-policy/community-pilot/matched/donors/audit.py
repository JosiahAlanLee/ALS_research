"""Check the selected IRS disclosures and optionally a saved Trace grant table."""
import csv
import hashlib
import html
import re
import subprocess
import sys
from itertools import groupby
from pathlib import Path
from xml.etree import ElementTree as ET


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: {actual!r} != {expected!r}")


def measure(root, row):
    kind, target = row["measure"], row["recipient"]
    if kind == "990-PF paid":
        item, = [g for g in root.iter("GrantOrContributionPdDurYrGrp")
                 if g.findtext("RecipientBusinessName/BusinessNameLine1Txt") == target]
        return item.findtext("Amt"), item.findtext("GrantOrContributionPurposeTxt")
    if kind == "Schedule I":
        item, = [g for g in root.findall("ReturnData/IRS990ScheduleI/RecipientTable")
                 if g.findtext("RecipientEIN") == target]
        return item.findtext("CashGrantAmt"), item.findtext("PurposeOfGrantTxt")
    field = {"contributions": "CYContributionsGrantsAmt",
             "prior contributions": "PYContributionsGrantsAmt"}[kind]
    return root.findtext("ReturnData/IRS990/" + field), ""


def verify(folder):
    with Path(__file__).with_name("grants.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    check(len(rows), 22, "measures")
    check(len({r["object_id"] for r in rows}), 11, "returns")
    for obj, block in groupby(rows, lambda r: r["object_id"]):
        group = list(block)
        path = folder / Path(group[0]["zip"]).name
        raw = subprocess.check_output(["7z", "e", "-so", "-r", str(path.resolve()), "*" + obj + "*"])
        digest = hashlib.sha256(raw).hexdigest()
        root = ET.fromstring(raw)
        for elem in root.iter():
            elem.tag = elem.tag.split("}")[-1]
        for row in group:
            check(digest, row["xml_sha256"], obj)
            check(row["zip"], group[0]["zip"], obj)
            for field, tag in [("ein", "Filer/EIN"), ("period_end", "TaxPeriodEndDt"),
                               ("filer", "Filer/BusinessName/BusinessNameLine1Txt")]:
                check(root.findtext("ReturnHeader/" + tag), row[field], obj)
            value, purpose = measure(root, row)
            check(value, row["usd"], obj)
            check(purpose[:32], row["purpose_extract"], obj)
    print("Verified 22 measures in 11 IRS returns")


def scan(path):
    page = path.read_bytes()
    digest = hashlib.sha256(page).hexdigest()
    check(digest, "fb184f6e9d5242667c70abef9ac70b1bfdb7533eafcff33c0ce1409c9e1a54e6",
          "Trace snapshot changed, review coverage and names before comparing")
    tables = re.findall(r"<table.*?</table>", page.decode(), re.S)
    table, = [t for t in tables if "Recipient" in t and "Purpose" in t]
    rows = re.findall(r"<tr.*?</tr>", table, re.S)[1:]
    check(len(rows), 203, "Trace records")
    pattern = re.compile(r"machine intelligence research|\bMIRI\b|horizon institute|"
                         r"secure future research|control\s*ai\b|techcongress", re.I)
    control = re.compile("Longview Philanthropy|Giving What We Can|Effective Ventures", re.I)
    matches, known = [], []
    for row in rows:
        text = " ".join(html.unescape(re.sub("<.*?>", " ", row)).split())
        if pattern.search(text):
            matches.append(text[:120])
        if control.search(text):
            known.append(text[:120])
    check(len(known), 5, "positive control rows, including a mention in a purpose")
    check(matches, [], "target matches")
    print("203 Trace rows, 5 comparison hits and no target matches")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
    if len(sys.argv) == 3:
        scan(Path(sys.argv[2]))
