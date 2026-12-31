"""Check dated ledger rows against ClinicalTrials.gov. Never rewrite evidence."""
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

HEADERS = {"User-Agent": "ALS-Research-Tracker/1.1 (+https://github.com/JosiahAlanLee/ALS_research)"}

LEDGER = Path(__file__).with_name("ai-drug-discovery-ledger.md")


def main():
    seen = set()
    changed = False
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or "clinicaltrials.gov/study/" not in line:
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        match = re.search(r"/study/(NCT\d{8})\)", fields[0])
        if len(fields) != 5 or not match or match[1] in seen:
            sys.exit(f"Invalid or duplicate trial row: {line}")
        nct = match[1]
        seen.add(nct)
        with urlopen(Request(f"https://clinicaltrials.gov/api/v2/studies/{nct}", headers=HEADERS), timeout=20) as response:
            study = json.load(response)
        protocol = study["protocolSection"]
        if protocol["identificationModule"]["nctId"] != nct:
            sys.exit(f"{nct}: registry ID mismatch")
        status = protocol["statusModule"]
        current = [
            status["overallStatus"].replace("_", " ").lower(),
            status["lastUpdatePostDateStruct"]["date"],
            "yes" if study["hasResults"] else "no",
        ]
        expected = [s.lower().replace(",", "") for s in fields[1:4]]
        if current != expected:
            changed = True
            print(f"{nct} REVIEW {expected} -> {current}")
        else:
            print(f"{nct} OK")
    if not seen:
        sys.exit("No trial rows found")
    print(f"Checked {len(seen)} trial records")
    return int(changed)


if __name__ == "__main__":
    sys.exit(main())
