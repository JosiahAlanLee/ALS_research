"""Verify selected institutional grants and Tallinn's donor-side records, Python 3.10+."""
import argparse
from collections import defaultdict
import csv
from decimal import Decimal as D
from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET

from audit import rows, output, check

# Fixed legal-name crosswalk. No fuzzy matches to project names or individuals.
names = {
    "Berkeley Existential Risk Initiative": "814820272",
    "Center for Applied Rationality": "453100226",
    "Effective Ventures Foundation USA": "471988398",
    "Founders Pledge": "371795297",
    "Machine Intelligence Research Institute": "582565917",
    "Rethink Priorities": "843896318",
    "Manifold for Charity": "883668801",
    "Lightcone Infrastructure": "920861538",
    "Palisade Research": "931591014",
    "Artificial Intelligence Forecasting": "994320292",
}
sponsors = {"SFF": "205205488", "SFF-spec": "205205488", "FP-US": "371795297"}
nav = "921117448"
endpoints = ["232888152", "954761276"]


def rebuild(folder, write):
    grants, donor, routes = [], [], defaultdict(list)
    for s in rows("wealth-sources.csv"):
        path = folder / s["filename"]
        data = path.read_bytes()
        check(sha256(data).hexdigest() == s["sha256"], path.name)
        if path.suffix != ".xml":
            continue
        doc = ET.fromstring(data)
        for n in doc.iter():
            n.tag = n.tag.split("}")[-1]
        ein = doc.findtext("ReturnHeader/Filer/EIN")
        check(ein == s["ein"], path.name)
        year = doc.findtext("ReturnHeader/TaxPeriodEndDt")[:4]
        if ein == "845162617":
            check("JED MCCALEB" in [e.text for e in doc.iter("ContributingManagerNm")], path.name)
        if ein == nav and year == "2023":
            check(doc.findtext(".//IRS990/CYContributionsGrantsAmt") == "1309000000", path.name)
        for g in doc.findall(".//IRS990ScheduleI/RecipientTable"):
            dest = g.findtext("RecipientEIN")
            if not ((ein == nav and dest in endpoints) or
                    (ein in sponsors.values() and dest in set(names.values()) | {nav})):
                continue
            grants.append([year, path.stem, ein, dest, g.findtext("RecipientBusinessName/BusinessNameLine1Txt"),
                           int(g.findtext("CashGrantAmt", "0")), int(g.findtext("NonCashAssistanceAmt", "0")),
                           g.findtext("PurposeOfGrantTxt", "")])
    with (folder / "donations.csv").open(encoding="utf-8-sig", newline="") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            date, via, cur, dest = [r[k] for k in ("disbursed", "via", "cur", "recipient")]
            amt = D(r["amount"].replace(",", ""))
            if via in ("TCF", "FP-US", "FP-UK") or cur in ("BTC", "ETH"):
                routes[via, cur].append(amt)
            if date.startswith("2024-") and via in sponsors and cur == "USD" and dest in names:
                donor.append([n, date, via, names[dest], dest, amt, r["purpose"]])
    output("institutional.csv", "year object_id payer_ein recipient_ein recipient cash_usd noncash_usd purpose",
           sorted(grants), write)
    output("tallinn-2024.csv", "source_line disbursed via recipient_ein recipient usd purpose", donor, write)
    output("routes.csv", "via currency rows units",
           [[v, c, len(a), sum(a)] for (v, c), a in sorted(routes.items())], write)


def verify(write):
    grants = rows("institutional.csv")
    totals, side = defaultdict(int), defaultdict(int)
    for g in grants:
        totals[g["year"], g["payer_ein"], g["recipient_ein"]] += int(g["cash_usd"])
    check(totals["2023", "205205488", nav] == 1309000000, "endowment")
    for dest, expected in zip(endpoints, [38700000, 43820000]):
        check(sum(totals[str(y), nav, dest] for y in (2023, 2024, 2025)) == expected, dest)
    for r in rows("tallinn-2024.csv"):
        check(names[r["recipient"]] == r["recipient_ein"], r)
        side[sponsors[r["via"]], r["recipient_ein"]] += int(r["usd"])
    table = []
    for (payer, dest), amt in sorted(side.items()):
        sponsor = totals.get(("2024", payer, dest))
        table.append([payer, dest, next(k for k, v in names.items() if v == dest), amt,
                      sponsor if sponsor is not None else "", "equal" if sponsor == amt else
                      "no_row" if sponsor is None else "different"])
    output("comparison.csv", "sponsor_ein recipient_ein recipient donor_usd sponsor_cash_usd comparison",
           table, write)
    print("2024 equal annual amounts:", sum(t[-1] == "equal" for t in table), "of", len(table))
    floor = reported = 0
    for row in rows("pledge.csv"):
        low = D(row["reported_eth_low_usd"])
        check(max(2000000, low * 20000) == int(row["calculated_floor_usd"]), row)
        floor += int(row["calculated_floor_usd"])
        reported += int(row["reported_usd"])
    check((floor, reported) == (102241600, 146800000), "pledge totals")
    print("Verified sponsor totals, Navigation payments and ETH pledge arithmetic.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path, nargs="?")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    if args.write and not args.folder:
        p.error("provide original files with --write")
    if args.folder:
        rebuild(args.folder, args.write)
    verify(args.write)
