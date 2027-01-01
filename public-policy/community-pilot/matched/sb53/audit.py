"""Offline checks. Optional argument is a directory with the six original PDFs."""
import csv
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent


def read(path):
    with (BASE / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(test, message):
    if not test:
        raise ValueError(message)


def check_rows():
    ledger = read("evidence.csv")
    check(len(set(r["id"] for r in ledger)) == len(ledger), "duplicate ID")
    for row in ledger:
        check(all(row.values()) and row["url"].startswith("https://"), row)
    reports = read("../california/lobby.csv")
    subset = [r for r in reports if "SB 53 IMPLEMENTATION" in r["subjects"].upper()]
    ids = ["3111326", "3147750", "3181248", "3228468"]
    check(sorted(r["filing"] for r in subset) == ids, "implementation sample changed")
    check(all(r["filer"] == "1479390" and "GOVERNOR'S OFFICE" in r["subjects"]
              for r in subset), "check filer and office")
    check([r["filing"] for r in subset if "DEPARTMENT OF JUSTICE" in r["subjects"]]
          == ["3228468"], "DOJ reference changed")
    total = sum(Decimal(r["period_total"]) for r in subset if r["through"].startswith("2026-"))
    check(total == Decimal("278653.19"), "check 2026 all-subject total")
    variants = [r for r in reports if "SB 53 IMPL" in r["subjects"].upper() and r not in subset]
    check([r["filing"] for r in variants] == ["3111017"] and
          "SB 53 IMPLENTATION, FUTURE CHILD SAFETY LEGISLATION: LEGISLATURE"
          in variants[0]["subjects"], "recheck variant spellings and offices")
    check(any(r["locator"] == "3111017" for r in ledger), "missing Encode variant")
    by_id = {r["filing"]: r for r in reports}
    for row in ledger:
        if row["kind"] == "filing":
            original = by_id[row["locator"]]
            check(original["through"] == row["date"] and original["organization"].lower()
                  == row["from"].lower(), row)
    check(set(ids) <= {r["locator"] for r in ledger}, "missing filing")
    check("Office of Emergency Service re: SB 53" in by_id["3145971"]["subjects"],
          "check original spelling")
    print(f"{len(ledger)} entries, {len(subset)} exact matches and 1 spelling variant, "
          f"2026 Q1–Q3 all subjects ${total:,.2f}")


def check_documents(folder):
    for record in read("pdfs.csv"):
        path = folder / record["file"]
        check(sha256(path.read_bytes()).hexdigest() == record["sha256"], path)
    pages = subprocess.check_output(
        ["pdftotext", "-layout", str(folder / "cdt26.pdf"), "-"]
    ).decode("utf-8").split("\f")
    for page, question, expected in [
        (36, 5, "4f2afa76acd4fd9562a6355e6cfbf4525a726402cfb6291b20a09fa5f1bb989f"),
        (37, 6, "a2a98ba0f43c7d9156de3e27b3a176e3bc59fbf14c0d4c0bd53dbb6f0519e907")
    ]:
        body = pages[page - 1].split(f"Question {question}", 1)[1]
        answers = []
        for org in ("Encode AI", "Secure AI Project"):
            block, = [b for b in body.split("\n\n")
                      if any(line[:34].strip() == org for line in b.splitlines())]
            answers.append(" ".join(" ".join(line[34:] for line in block.splitlines()).split()))
        check(answers[0] == answers[1] and sha256(answers[0].encode()).hexdigest() == expected,
              f"check extraction on page {page}")
        print(f"Q{question} exact match, {len(answers[0].split())} words, SHA256 {expected}")


if __name__ == "__main__":
    check_rows()
    if len(sys.argv) > 1:
        check_documents(Path(sys.argv[1]))
