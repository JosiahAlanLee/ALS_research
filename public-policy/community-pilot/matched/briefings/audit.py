"""Verify the congressional policy review's nonprofit figures from public IRS ZIPs."""
import csv
import hashlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: {actual!r} != {expected!r}")


def read_return(folder, row):
    obj = row["object_id"]
    with ZipFile(folder / Path(row["archive"]).name) as archive:
        member, = [n for n in archive.namelist()
                   if obj in Path(n).name and n.lower().endswith(".xml")]
        try:
            data = archive.read(member)
        except NotImplementedError:  # Some IRS batches use Deflate64.
            data = subprocess.check_output(
                ["7z", "x", "-so", "-spd", str(Path(archive.filename).absolute()), member]
            )
    check(hashlib.sha256(data).hexdigest(), row["xml_sha256"], obj)
    root = ET.fromstring(data)
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    check(root.findtext("ReturnHeader/Filer/EIN"), row["ein"], obj)
    check(root.findtext("ReturnHeader/TaxPeriodEndDt"), row["end"], obj)
    return root.find("ReturnData")


def amount(data, row):
    kind = row["measure"]
    desc = row["description"]
    if kind == "grant":
        grant, = [g for g in data.findall("IRS990ScheduleI/RecipientTable")
                  if g.findtext("RecipientEIN") == row["recipient_ein"]
                  and g.findtext("PurposeOfGrantTxt") == desc]
        return grant.findtext("CashGrantAmt")
    if kind == "noncash":
        gift, = [g for g in data.findall("IRS990ScheduleM/OtherNonCashContriTableGrp")
                 if g.findtext("Desc") == desc]
        check(gift.findtext("ContributionCnt"), "1", desc)
        return gift.findtext("NoncashContributionsRptF990Amt")
    if kind == "expenses":
        expense, = [g for g in data.findall("IRS990/OtherExpensesGrp")
                    if g.findtext("Desc") == desc]
        return expense.findtext("TotalAmt")
    if kind == "direct lobbying":
        return data.findtext("IRS990ScheduleC//TotalDirectLobbyingGrp/FilingOrganizationsTotalAmt")
    if kind == "contributions":
        if data.find("IRS990EZ") is not None:
            return data.findtext("IRS990EZ/ContributionsGiftsGrantsEtcAmt")
        return data.findtext("IRS990/CYContributionsGrantsAmt")
    raise ValueError(kind)


def main(folder):
    with Path(__file__).with_name("filings.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    check(len(rows), 11, "measure count")
    objects = {r["object_id"] for r in rows}
    check(len(objects), 8, "return count")
    for obj in sorted(objects):
        group = [r for r in rows if r["object_id"] == obj]
        data = read_return(folder, group[0])
        for row in group:
            for key in ("ein", "end", "archive", "xml_sha256"):
                check(row[key], group[0][key], obj)
            check(amount(data, row), row["usd"], f"{obj} {row['measure']}")
    print(f"Verified {len(rows)} measures from {len(objects)} IRS returns")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
