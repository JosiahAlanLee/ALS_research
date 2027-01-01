"""Check the settlement follow-up against public filings. Use --write to regenerate extracts."""
import argparse
import csv
from decimal import Decimal
from pathlib import Path
import re

from audit import HERE, load_xml, pdf_page, require, restricted, sha, verify


def grant_rows(folder):
    names = {"EFFECTIVE VENTURES FOUNDATION": "OXFORD",
             "EFFECTIVE VENTURES FOUNDATION USA INC": "SAN FRANCISCO"}
    rows = []
    with (HERE / "settlement-sources.csv").open(newline="") as stream:
        for source in csv.DictReader(stream):
            path = folder / source["filename"]
            require(sha(path.read_bytes()) == source["sha256"], path.name)
            root = load_xml(folder, path.stem)
            end = root.findtext("./ReturnHeader/TaxPeriodEndDt")
            require(root.findtext("./ReturnHeader/Filer/EIN") == "461008520", end)
            for kind, tag in [("paid", "GrantOrContributionPdDurYrGrp"),
                              ("future", "GrantOrContriApprvForFutGrp")]:
                for g in root.iter(tag):
                    name = g.findtext("RecipientBusinessName/BusinessNameLine1Txt", "")
                    if not name.startswith("EFFECTIVE VENTURES"):
                        continue
                    city = g.findtext(".//CityNm")
                    require(name in names and names[name] == city, (name, city))
                    purpose = g.findtext("GrantOrContributionPurposeTxt")
                    rows.append([end, source["irs_object"], kind, name, city,
                                 int(g.findtext("Amt")), purpose])
    paid = [r for r in rows if r[2] == "paid"]
    require(len(paid) == 46 and len(rows) == 56, "grant count")
    require(sorted((r[0], r[4], r[5]) for r in paid if r[6] == "GENERAL SUPPORT") ==
            [("2023-06-30", "OXFORD", 5500000), ("2023-06-30", "OXFORD", 5925000),
             ("2024-06-30", "SAN FRANCISCO", 3850000)], "general support")
    require(not any(re.search("ftx|settlement|clawback", r[6], re.I) for r in rows),
            "check purpose descriptions")
    return rows


def crypto_rows(folder):
    rows = []
    for file, start, end, page in [
        ("us2020", "2020-01-01", "2020-12-31", 42),
        ("us2021", "2021-01-01", "2021-06-30", 40),
        ("us22", "2021-07-01", "2022-06-30", 63),
        ("us23", "2022-07-01", "2023-06-30", 54),
        ("us24", "2023-07-01", "2024-06-30", 55),
    ]:
        m = re.search(r"25 Other .*?CRYPTOCURRENCY \) [✔X] (\d+) ([\d,]+)\.? (FMV|SALES PRICE)",
                      pdf_page(folder, file, page))
        h = re.search(r"h Total\. Add lines 1a[-–]1f\D+([\d,]+)", pdf_page(folder, file, 9))
        require(m and h, file)
        amount = int(m[2].replace(",", ""))
        total = int(h[1].replace(",", ""))
        rows.append([file, start, end, page, int(m[1]), amount, m[3], total,
                     f"{Decimal(100) * amount / total:.2f}"])
    require(sum(r[5] for r in rows) == 21471506 and sum(r[7] for r in rows) == 224517703,
            "five-period contribution totals")
    require("1,679,793." in pdf_page(folder, "us24", 22), "Schedule B contributor 2")
    require("CRYPTOCURRENCY 2 $ 1,129,793. 11/16/23" in pdf_page(folder, "us24", 23),
            "Schedule B noncash property")
    require("CRYPTOCURRENCY" not in pdf_page(folder, "us25", 52).upper(), "FY25 Schedule M")
    return rows


def uk_check(folder):
    data = restricted(folder)
    closures = [(year, name, opening) for year, name, opening, income, cost, move, close, *_ in data
                if opening > 0 and income == -opening and cost == move == close == 0]
    require(sorted(closures) == [(2023, "EA Grants", 409), (2024, "LE Project", 107022),
                                 (2024, "The Precipice", 77911),
                                 (2025, "Ringfenced Funds", 274451)], closures)
    fund = [r[2:7] for r in data if r[1] == "Ringfenced Funds"]
    require(fund == [[0, 3580291, -3340021, 0, 240270],
                     [240270, 48931, -14750, 0, 274451],
                     [274451, -274451, 0, 0, 0]], fund)
    negatives = [r[3] for r in data if r[0] == 2025 and r[3] < 0]
    require((len(negatives), sum(negatives)) == (10, -1131370), negatives)
    require("as reductions of income" in pdf_page(folder, "uk25", 38), "note 18")
    print("Checked three ringfenced balances and four closures with the same presentation")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    verify(args.folder)
    uk_check(args.folder)
    for filename, fields, data in [
        ("good-ventures-usd.csv", "fy_end irs_object status recipient city usd purpose",
         grant_rows(args.folder)),
        ("crypto-usd.csv", "source start end schedule_m_page items_or_contributions crypto_usd "
         "valuation contributions_usd share_pct", crypto_rows(args.folder)),
    ]:
        expected = [fields.split()] + [list(map(str, row)) for row in data]
        path = HERE / filename
        if args.write:
            with path.open("w", newline="", encoding="utf-8") as f:
                csv.writer(f, lineterminator="\n").writerows(expected)
        with path.open(newline="", encoding="utf-8") as f:
            require(list(csv.reader(f)) == expected, filename)
        print(f"Checked {len(data)} rows in {filename}")
