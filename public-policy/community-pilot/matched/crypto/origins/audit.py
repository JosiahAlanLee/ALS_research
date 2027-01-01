"""Read filing hashes and trace each explicitly described Schedule M item. Python 3.10+."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
NAMES = {"453100226": "Center for Applied Rationality", "271661997": "GiveDirectly",
         "208625442": "GiveWell (The Clear Fund)", "933629215": "Giving What We Can USA",
         "920861538": "Lightcone Infrastructure", "582565917": "MIRI",
         "883668801": "Manifold for Charity", "471052538": "Future of Life Institute"}


def check(ok, label):
    if not ok:
        raise ValueError(label)


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def output(name, fields, table, write):
    expected = [fields.split()] + [[str(x) for x in row] for row in table]
    path = ROOT / name
    if write:
        with path.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(expected)
    with path.open(encoding="utf-8", newline="") as f:
        check(list(csv.reader(f)) == expected, name)


def panel(folder, write):
    coverage, items, seen = [], [], set()
    for row in rows("irs-sources.csv"):
        obj, ein, year = (row[k] for k in ("object_id", "ein", "year"))
        data = (folder / (obj + ".xml")).read_bytes()
        check(hashlib.sha256(data).hexdigest() == row["sha256"], obj)
        doc = ET.fromstring(data)
        for node in doc.iter():
            node.tag = node.tag.split("}")[-1]
        h = doc.find("ReturnHeader")
        check(h.findtext("Filer/EIN") == ein and h.findtext("TaxPeriodBeginDt") == year + "-01-01"
              and h.findtext("TaxPeriodEndDt") == year + "-12-31", obj)
        amended = doc.findtext(".//IRS990/AmendedReturnInd") in ("X", "true", "1")
        check(amended == (row["status"] == "amended"), obj)
        if row["status"] == "superseded":
            check(obj == "202611709349300926", obj)
            continue
        check((ein, year) not in seen, obj)
        seen.add((ein, year))
        total = int(doc.findtext(".//IRS990/CYContributionsGrantsAmt"))
        crypto, review = [], []
        for line in doc.findall(".//IRS990ScheduleM/*"):
            if line.find("NoncashContributionsRptF990Amt") is None:
                continue
            desc = line.findtext("Desc", "")
            method = line.findtext("MethodOfDeterminingRevenuesTxt", "")
            amount = int(line.findtext("NoncashContributionsRptF990Amt"))
            if re.search("crypto|bitcoin|ethereum|digital asset", desc, re.I):
                crypto.append(amount)
                kind = "explicit"
            elif "crypto" in method.lower():
                review.append(amount)
                kind = "method_only"
            else:
                continue
            items.append([NAMES[ein], year, obj, kind, line.tag, desc,
                          line.findtext("ContributionCnt", ""), amount, method])
        if crypto:
            check(sum(crypto) <= int(doc.findtext(".//IRS990/NoncashContributionsAmt")) <= total, obj)
        coverage.append([NAMES[ein], ein, year, obj, total, sum(crypto) if crypto else "",
                         sum(review) if review else "", "present" if doc.find(".//IRS990ScheduleM")
                         is not None else "absent"])
    check(seen == {(e, y) for e in NAMES for y in ("2024", "2025")}, "coverage")
    output("annual.csv", "recipient ein year object_id contributions_usd explicit_crypto_usd "
           "method_only_usd schedule_m", sorted(coverage), write)
    output("items.csv", "recipient year object_id status group description item_count usd valuation",
           sorted(items), write)


def verify():
    annual = rows("annual.csv")
    items = rows("items.csv")
    active = {r["object_id"] for r in rows("irs-sources.csv") if r["status"] != "superseded"}
    check(len(active) == len(annual) == 16 and active == {r["object_id"] for r in annual}, "panel")
    check({r["object_id"] for r in items} <= active, "unknown item")
    for r in annual:
        for kind, col in [("explicit", "explicit_crypto_usd"), ("method_only", "method_only_usd")]:
            values = [int(i["usd"]) for i in items
                      if i["object_id"] == r["object_id"] and i["status"] == kind]
            check((str(sum(values)) if values else "") == r[col], (r["recipient"], col))
    for y in ["2024", "2025"]:
        a = [int(r["explicit_crypto_usd"]) for r in annual if r["year"] == y and r["explicit_crypto_usd"]]
        print(y, len(a), "filers with explicit crypto rows, gross USD", sum(a))
    check(sum(int(r["method_only_usd"] or 0) for r in annual) == 314736, "ambiguous rows")
    for r in rows("../../briefings/filings.csv"):
        if r["measure"] == "noncash" and r["ein"] == "582565917":
            check(any(a["object_id"] == r["object_id"] and a["explicit_crypto_usd"] == r["usd"]
                      for a in annual), "MIRI")
    ev = rows("../../effective-ventures/crypto-usd.csv")
    check(sum(int(r["crypto_usd"]) for r in ev) == 21471506, "EV panel")

    ledger = rows("flows.csv")
    by_id = {r["id"]: r for r in ledger}
    sources = {r["source_id"]: r["url"] for r in rows("sources.csv")}
    check(len(by_id) == len(ledger), "duplicate event ID")
    for r in ledger:
        key = r["id"]
        check(r["sources"] and set(r["sources"].split()) <= sources.keys(), key)
        check(bool(r["value"]) == bool(r["currency"]), key)
        check(bool(r["upper_value"]) == (r["status"] == "band"), key)
        if r["upper_value"]:
            check(int(r["upper_value"]) > int(r["value"]), key)
        if r["asset_received"] == "unknown":
            check(not r["units"], key)
        if r["status"] in {"liquidation", "allocation", "alleged_transfer", "reported_subtotal"}:
            check(r["related_id"], key)
        seen = set()
        while key:
            check(key in by_id and key not in seen, key)
            seen.add(key)
            key = by_id[key]["related_id"]
    check(all(u.startswith("https://") or (ROOT / u).is_file() for u in sources.values()), "links")
    def value(k):
        return int(by_id[k]["value"])
    check(value("ev") == sum(int(r["crypto_usd"]) for r in ev), "EV overlap")
    check(value("shib") == int(next(r["usd"] for r in rows("../../briefings/filings.csv")
                                   if r["object_id"] == "202400669349300240"
                                   and "SHIBA INU" in r["description"])), "FLI")
    check(value("m21m") - value("m21sale") == 497359, "valuation vs sale")
    check(value("m17v") + value("m21v") == 5142129, "Buterin ETH")
    check(value("man500") + value("man8") == value("ftxman"), "Manifold grant components")
    check(value("m25") == int(next(r["explicit_crypto_usd"] for r in annual
                                 if r["recipient"] == "MIRI" and r["year"] == "2025")), "MIRI overlap")
    check(sum(value(k) for k in ("jed20", "jed21a", "jed21b")) == 750000, "SFF recommendations")
    print(f"{len(ledger)} linked records, {len(sources)} sources, {len(annual)} charity-years")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path, nargs="?", help="folder of IRS XML files named OBJECT_ID.xml")
    p.add_argument("--write", action="store_true", help="regenerate annual.csv and items.csv")
    args = p.parse_args()
    if args.write and not args.folder:
        p.error("--write requires XML inputs")
    if args.folder:
        panel(args.folder, args.write)
    verify()
