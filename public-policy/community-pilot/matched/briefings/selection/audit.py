"""Reconcile the selected 2024 donor entries and congressional case records offline."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
MATCHED = HERE.parents[1]


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def validate(path, digest):
    check(sha256(path.read_bytes()).hexdigest() == digest, f"Changed source: {path}")


def check_panel():
    panel = rows(HERE / "panel.csv")
    gifts = rows(HERE / "support.csv")
    check(len(panel) == len({w["witness"] for w in panel}) == 5, "panel")
    check(all(w["nomination_source"] == "unresolved" for w in panel), "nominations")
    counted = Counter()
    sums = Counter()
    for g in gifts:
        check(g["disbursed"].startswith("2024-"), "period")
        counted[g["project_key"]] += int(g["usd"])
        sums[g["project_key"], g["via"]] += int(g["usd"])
    for w in panel:
        key = w["project_key"]
        check(w["donor_2024_usd"] == (str(counted[key]) if key else ""), w["witness"])
    check(len(gifts) == 6 and len({tuple(g.values()) for g in gifts}) == 6, "gift rows")
    check(len(counted) == sum(bool(w["project_key"]) for w in panel) == 3, "projects")
    check(set(counted) == {w["project_key"] for w in panel if w["project_key"]}, "join")
    check(sum(counted.values()) == 770000, "total")
    print("5 witnesses, 3 project matches, 6 donor rows, USD 770,000")
    return gifts, sums


def check_grants():
    rows_in = rows(MATCHED / "donors/grants.csv")
    for oid, recipient, usd, purpose in [
        ("202441369349105564", "HORIZON INSTITUTE FOR PUBLIC SERVICE", "11837990", "GENERAL SUPPORT"),
        ("202441209349301334", "811839685", "240000", "FELLOWSHIP GRANT"),
        ("202633159349302478", "811839685", "90000", "INSTITUTIONAL GRANT"),
    ]:
        check(sum((r["object_id"], r["recipient"], r["usd"], r["purpose_extract"])
                  == (oid, recipient, usd, purpose) for r in rows_in) == 1, oid)
    print("3 grant amounts and purposes checked against the existing filing ledger")


def check_sources(folder, gifts, sums):
    manifest = rows(MATCHED / "crypto/origins/wealth-sources.csv")
    fp = "202523079349303352.xml"
    sv = "202543149349305759.xml"
    for filename in ("donations.csv", fp, sv):
        digest, = [r["sha256"] for r in manifest if r["filename"] == filename]
        validate(folder / filename, digest)
    fields = ["disbursed", "via", "recipient", "purpose"]
    disclosed = Counter(tuple(r[f] for f in fields) + (r["amount"].replace(",", ""),)
                        for r in rows(folder / "donations.csv") if r["cur"] == "USD")
    for g in gifts:
        check(disclosed[tuple(g[f] for f in fields) + (g["usd"],)] == 1, g["disbursed"])
    for filename, project, route, ein in [
        (fp, "metr", "FP-US", "991219864"),
        (fp, "futures", "FP-US", "994320292"),
        (sv, "metr", "SFF-spec", "991219864"),
    ]:
        grants = ET.parse(folder / filename).findall(".//{*}IRS990ScheduleI/{*}RecipientTable")
        cash = sum(int(r.findtext("{*}CashGrantAmt", "0")) for r in grants
                   if r.findtext("{*}RecipientEIN") == ein)
        check(cash == sums[project, route] > 0, (filename, project, route))
        print(filename, ein, cash, "annual match only")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wealth", type=Path, help="hashed donor CSV and two unzipped IRS returns")
    parser.add_argument("--rosters", type=Path, help="four PDFs named in rosters.csv")
    args = parser.parse_args()
    entries, totals = check_panel()
    check_grants()
    if args.wealth:
        check_sources(args.wealth, entries, totals)
    if args.rosters:
        for row in rows(HERE / "rosters.csv"):
            validate(args.rosters / row["source"], row["sha256"])
        print("4 roster hashes verified. Page interpretation is manual.")
