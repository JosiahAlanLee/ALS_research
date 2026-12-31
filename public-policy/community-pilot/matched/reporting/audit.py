"""Check narrow, named funding links. Pass a source directory to rebuild the ledgers."""
import csv
import hashlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
IRS = {
    "202521139349301937": "2025_TEOS_XML_04A",
    "202621259349303312": "2026_TEOS_XML_05A",
    "202601359349300640": "2026_TEOS_XML_05A",
    "202642369349300764": "2026_TEOS_XML_08A",
    "202633179349310548": "2026_TEOS_XML_11A",
    "202623209349325787": "2026_TEOS_XML_11A",
    "202642999349300239": "2026_TEOS_XML_11B",
    "202603209349318995": "2026_TEOS_XML_11C",
    "202603109349302575": "2026_TEOS_XML_11C",
    "202603139349306375": "2026_TEOS_XML_11C",
    "202603219349202255": "2026_TEOS_XML_11C",
    "202603199349300710": "2026_TEOS_XML_11C",
}
MORE = "2050544 2016932 1989237 1960598 1936879 1906625 2055542 2032593 2024915 1994590 1982202 1978523 1965780 1940636 1908215 2054475 2034917 2023499 1993865".split()
NAMES = {"PUBLIC FIRST ACTION", "PUBLIC FIRST", "GUARDRAILS ACTION",
         "AMERICANS FOR RESPONSIBLE INNOVATION", "CENTER FOR AI SAFETY ACTION FUND",
         "EFFECTIVE VENTURES FOUNDATION USA", "LIGHTCONE INFRASTRUCTURE",
         "LIGHTCONE FOUNDATION", "FUTURE OF LIFE INSTITUTE", "COEFFICIENT GIVING ACTION FUND",
         "CENTRE FOR EFFECTIVE ALTRUISM", "MACHINE INTELLIGENCE RESEARCH INSTITUTE"}


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f))


def emit(name, header, rows):
    with (HERE / name).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(sorted(rows))


def build(folder):
    sources, entries, forms, details = [], [], [], []
    for obj, batch in IRS.items():
        short = ("2025" if batch.startswith("2025") else "") + batch[-3:]
        raw = subprocess.check_output(["unzip", "-p", folder / (short + ".zip"), "*" + obj + "*"])
        t = ET.fromstring(raw)
        for e in t.iter():
            e.tag = e.tag.split("}")[-1]
        ein = t.findtext(".//Filer/EIN")
        sources.append((obj, ein, t.findtext(".//Filer//CityNm"), t.findtext(".//TaxPeriodBeginDt"),
                        t.findtext(".//TaxPeriodEndDt"), hashlib.sha256(raw).hexdigest(),
                        f"https://apps.irs.gov/pub/epostcard/990/xml/{batch[:4]}/{batch}.zip"))
        for a in t.findall(".//RecipientTable"):
            if a.findtext("RecipientEIN") in {"471052538", "920636259", "933248564", "334885213"}:
                entries.append((obj, "I", a.findtext(".//BusinessNameLine1Txt"), a.findtext("CashGrantAmt")))
        for a in t.findall(".//TransactionsRelatedOrgGrp"):
            name = a.findtext(".//BusinessNameLine1Txt")
            if name in {"FUTURE OF LIFE INSTITUTE", "LIGHTCONE FOUNDATION",
                        "EFFECTIVE VENTURES FOUNDATION USA INC", "FUTURE OF LIFE ACTION AND RESEARCH"}:
                entries.append((obj, "R-" + a.findtext("TransactionTypeTxt"), name, a.findtext("InvolvedAmt")))
        for a in t.findall(".//Section527PoliticalOrgGrp"):
            entries.append((obj, "C-527", a.findtext(".//BusinessNameLine1Txt"), a.findtext("PaidInternalFundsAmt")))
        for a in t.findall(".//IRS990ScheduleC"):
            for key in ["PoliticalExpendituresAmt", "GrantsOtherOrganizationsAmt", "RalliesDemonstrationsAmt",
                        "TotalLobbyingExpendituresAmt", "TotalLobbyingExpendGrp/FilingOrganizationsTotalAmt"]:
                if a.findtext(key):
                    entries.append((obj, "C", key, a.findtext(key)))
    base = {r["filing"]: r["sha256"] for r in read("../finance/filings.csv")}
    for num in list(base) + MORE:
        raw = (folder / ("" if num in base else "related") / (num + ".fec")).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if num in base:
            assert digest == base[num]
        rows = [s.rstrip("\r").split("\x1c") for s in raw.decode("latin1").split("\n")]
        head = rows[1]
        assert head[0] in ("F3XN", "F3XA")
        forms.append((head[1], head[13], head[14], num, digest, f"https://docquery.fec.gov/dcdev/posted/{num}.fec"))
        for r in rows:
            if not r[0].startswith(("SA", "SB")):
                continue
            name = re.sub(r" (INC|LTD)$", "", r[6].upper().replace(",", "").replace(".", "").strip())
            if name not in NAMES:
                continue
            kind = "in_kind" if "in-kind" in " ".join(r[22:]).lower() else {
                "SA15": "offset", "SB21B": "expense"}.get(r[0], "cash")
            details.append((head[1], r[19], name, r[0], r[20], kind, num, r[2], r[22]))
    emit("returns.csv", "object ein city start end sha256 archive", sources)
    emit("disclosures.csv", "object schedule counterparty_or_field usd", entries)
    emit("reports.csv", "committee start end filing sha256 url", forms)
    emit("pairs.csv", "committee date name schedule usd kind filing transaction purpose", details)


def check():
    assert {r["object"] for r in read("returns.csv")} == set(IRS)
    data = read("disclosures.csv")

    def total(obj, code, prefix):
        return sum(D(r["usd"]) for r in data if r["object"] == obj and r["schedule"] == code
                   and r["counterparty_or_field"].startswith(prefix))

    for sender, receiver, to, origin, value in [
        ("202521139349301937", "202621259349303312", "LIGHTCONE", "FUTURE OF LIFE INSTITUTE", 6511558),
        ("202621259349303312", "202521139349301937", "FUTURE OF LIFE INSTITUTE", "LIGHTCONE", 4250000),
        ("202603109349302575", "202603199349300710", "FUTURE OF LIFE ACTION", "FUTURE OF LIFE INSTITUTE", 400000),
    ]:
        assert total(sender, "I", to) == total(sender, "R-B", to) == total(receiver, "R-C", origin) == value
    assert total("202623209349325787", "I", "AMERICANS") == 9780872
    assert total("202601359349300640", "C", "TotalLobbying") == 680075
    reports = read("reports.csv")
    assert len({r["filing"] for r in reports}) == len(reports) == 45
    last, gaps = {}, []
    for r in reports:
        c = r["committee"]
        start, end = (date.fromisoformat(r[k]) for k in ("start", "end"))
        assert start <= end and (c not in last or last[c] < start)
        if c in last and last[c] + timedelta(days=1) != start:
            gaps.append((c, last[c] + timedelta(days=1), start - timedelta(days=1)))
        last[c] = end
    assert gaps == [("C00905257", date(2026, 10, 1), date(2026, 10, 14))]
    print("Unobserved F3X dates", gaps)
    assert len(last) == 7 and set(last.values()) == {date(2026, 11, 23)}
    legs = defaultdict(Counter)
    sums = Counter()
    for r in read("pairs.csv"):
        side = r["schedule"][:2]
        amount = D(r["usd"])
        if r["kind"] == "in_kind":
            legs[side][r["committee"], r["name"], r["date"], amount] += 1
        sums[r["name"], r["kind"], side] += amount
    assert legs["SA"] == legs["SB"] and sum(legs["SA"].values()) == 7
    assert sum(k[-1]*n for k, n in legs["SA"].items()) == D("128127.87")
    assert sums["GUARDRAILS ACTION", "expense", "SB"] == D("219.50")
    assert sums["AMERICANS FOR RESPONSIBLE INNOVATION", "offset", "SA"] == D("2898.16")
    assert total("202603219349202255", "C-527", "DEFENDING") == sum(
        D(r["usd"]) for r in read("pairs.csv") if r["committee"] == "C00928390"
        and r["name"] == "PUBLIC FIRST ACTION" and r["date"].startswith("2025")) == 50000
    for k, v in sorted(sums.items()):
        print(*k, v)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        sys.exit("Use python3.11+ audit.py [raw-directory] without optimization")
    if len(sys.argv) == 2:
        build(Path(sys.argv[1]))
    check()
