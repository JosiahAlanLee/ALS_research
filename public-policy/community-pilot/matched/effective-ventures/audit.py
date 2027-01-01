"""Reproduce UK restricted-fund movements and selected US grants from local public filings."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent


def require(value, label):
    if not value:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def number(s):
    s = s.replace(",", "")
    return 0 if s == "-" else int(s.replace("(", "-").replace(")", ""))


def restricted(folder):
    rows = []
    previous = None
    for year, file, page in [(2023, "uk24", 43), (2024, "uk24", 39), (2025, "uk25", 37)]:
        p = str(page)
        txt = subprocess.check_output(["pdftotext", "-f", p, "-l", p, "-layout",
                                       str(folder / (file + ".pdf")), "-"]).decode()
        lines = [" ".join(x.split()) for x in txt.splitlines()]
        start = lines.index("Restricted funds") + 1
        amounts = {}
        for line in lines[start:]:
            if not line:
                continue
            name, *rest = line.rsplit(" ", 5)
            values = tuple(map(number, rest))
            require(len(values) == 5 and name not in amounts, line)
            if name == "Total Restricted funds":
                break
            amounts[name] = values
        require(name == "Total Restricted funds", year)
        differences = tuple(a - b for a, b in zip(map(sum, zip(*amounts.values())), values))
        expected = (-1, 0, -2, 0, 0) if year == 2023 else (0, 0, 0, 0, 0)
        require(differences == expected, (year, "column totals", differences))
        require(sum(values[:4]) == values[-1], (year, "closing total"))
        if previous is not None:
            require(values[0] == previous, (year, "roll-forward"))
        previous = values[-1]
        require(all(abs(sum(v[:4]) - v[4]) <= 1 for v in amounts.values()), year)
        for name, v in amounts.items():
            rows.append([year, name, *v, sum(v[:4]) - v[-1], file, page])
    return rows


def load_xml(folder, name):
    root = ET.parse(folder / (name + ".xml")).getroot()
    for tag in root.iter():
        tag.tag = tag.tag.split("}")[-1]
    return root


def grants(folder):
    rows = []
    for file in ["us23", "us25", "gw24", "gw25"]:
        root = load_xml(folder, file)
        sender = root.findtext("ReturnHeader/Filer/EIN")
        end = root.findtext("ReturnHeader/TaxPeriodEndDt")
        for g in root.findall("ReturnData/IRS990ScheduleI/RecipientTable"):
            ein = g.findtext("RecipientEIN")
            if ein not in {"471988398", "933629215", "932664730", "874657441", "881678673",
                           "863605182", "276601178", "582565917", "333361748", "811839685"}:
                continue
            purpose = g.findtext("PurposeOfGrantTxt")
            parts = [number(x) for x in re.findall(r"\$([0-9][0-9,]*[0-9])", purpose)]
            amt = int(g.findtext("CashGrantAmt"))
            rows.append([file, end, sender, ein, g.findtext(".//BusinessNameLine1Txt"),
                         amt, sum(parts) - amt if parts else "", " ".join(purpose[:34].split())])
    return rows


def pdf_page(folder, file, page):
    return " ".join(subprocess.check_output(
        ["pdftotext", "-layout", "-f", str(page), "-l", str(page),
         str(folder / (file + ".pdf")), "-"]).decode().split())


def miri(folder):
    rows = []
    for file, end, page in (("us2019", "2019-12-31", 38), ("us2020", "2020-12-31", 38),
                            ("us2021", "2021-06-30", 38), ("us22", "2022-06-30", 52),
                            ("us23", "2023-06-30", 44)):
        page_text = pdf_page(folder, file, page)
        amount, = re.findall(r"58-2565917\s+(?:501\(C\)\(3\)\s+)?([0-9,]+)", page_text)
        rows.append([end, "471988398", "582565917", number(amount), file, page])
    return rows


def accounting(folder):
    us = load_xml(folder, "us23")
    d = us.find("ReturnData/IRS990ScheduleD")
    liability, = [int(g.findtext("Amt")) for g in d.findall("OtherLiabilitiesOrgGrp")
                  if g.findtext("Desc") == "SETTLEMENT LIABILITY"]
    require(liability == 22540000 == -int(us.findtext(".//OtherChangesInNetAssetsAmt")),
            "settlement reconciliation")
    require(int(d.findtext("TotExpnsEtcAuditedFinclStmtAmt")) - liability
            - int(d.findtext("DonatedServicesUseFcltsAmt")) ==
            int(d.findtext("TotalExpensesPerForm990Amt")), "audited expense reconciliation")
    for name, balances in [("us23", (40289029, 31416412)), ("us25", (18055796, 10290734))]:
        group = load_xml(folder, name).find(".//DonorRestrictionNetAssetsGrp")
        require(tuple(int(group.findtext(x)) for x in ("BOYAmt", "EOYAmt")) == balances, name)
    page = pdf_page(folder, "us24", 11)
    require("31,416,412" in page and "18,055,796" in page, "intermediate US balances")
    g = load_xml(folder, "gw25")
    uk, = [r for r in g.iter("TransactionsRelatedOrgGrp")
           if r.findtext(".//BusinessNameLine1Txt") == "GIVING WHAT WE CAN UK"]
    europe, = [r for r in g.iter("GrantsToOrgOutsideUSGrp")
               if "UK OPERATIONS" in r.findtext("PurposeOfGrantTxt", "")]
    require(uk.findtext("InvolvedAmt") == europe.findtext("CashGrantAmt") == "2500000"
            and "$2,500,000" in pdf_page(folder, "gw", 14), "one affiliate grant")
    court = pdf_page(folder, "debtors", 40)
    require("$22.54 million" in court and "$4.2 million" in court, "debtor disclosure")
    grants_page = pdf_page(folder, "uk25", 29)
    for match in ("Giving What We Can UK 4,908,020", "Non-Trivial 305,889",
                  "Effective Ventures Foundation USA, Inc 1,750,000"):
        require(match in grants_page, match)


def tables(folder):
    return {
        "restricted-gbp.csv": (["fy_end_year", "fund", "opening", "income", "expenditure",
                                "transfers", "closing", "calculated_minus_filed", "source",
                                "pdf_page"], restricted(folder)),
        "schedule-i-usd.csv": (["source", "period_end", "filer_ein", "recipient_ein",
                                "recipient_first_line", "cash_grant", "parts_minus_filed",
                                "purpose_excerpt"], grants(folder)),
        "miri-usd.csv": (["period_end", "filer_ein", "recipient_ein", "cash_grant",
                          "source", "pdf_page"], miri(folder)),
    }


def verify(folder):
    with (HERE / "sources.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            path = folder / row["filename"]
            require(sha(path.read_bytes()) == row["sha256"], path.name)
    accounting(folder)
    for name, (header, data) in tables(folder).items():
        with (HERE / name).open(encoding="utf-8", newline="") as f:
            require(list(csv.reader(f)) == [header] + [list(map(str, r)) for r in data], name)
        print(f"Verified {len(data)} rows in {name}")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
