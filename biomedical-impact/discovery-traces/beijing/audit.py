"""Audit the frozen comparison. Optional inputs are public ClinicalTrials.gov v2 JSON files."""
import argparse
import csv
import hashlib
import json
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IDS = "NCT04328675 NCT04524624 NCT06452888 NCT05903690 NCT05923905 NCT06645197 NCT07169175".split()
FIELDS = "id organization_id sponsor collaborators updated status count count_type sites_listed results source sha256".split()


def extract(folders):
    for nct in IDS:
        paths = [p / (nct + ".json") for p in folders if (p / (nct + ".json")).is_file()]
        if len(paths) != 1:
            raise ValueError(f"Expected one source file for {nct}, found {paths}")
        raw = paths[0].read_bytes()
        doc = json.loads(raw)
        trial = doc["protocolSection"]
        identity = trial["identificationModule"]
        assert identity["nctId"] == nct
        sponsor = trial["sponsorCollaboratorsModule"]
        status = trial["statusModule"]
        enrolled = trial["designModule"]["enrollmentInfo"]
        yield dict(zip(FIELDS, [
            nct, identity["orgStudyIdInfo"]["id"], sponsor["leadSponsor"]["name"],
            "|".join(v["name"] for v in sponsor.get("collaborators", [])),
            status["lastUpdatePostDateStruct"]["date"], status["overallStatus"],
            str(enrolled["count"]), enrolled["type"],
            str(len(trial.get("contactsLocationsModule", {}).get("locations", []))),
            str(int(doc["hasResults"])), "https://clinicaltrials.gov/api/v2/studies/" + nct,
            hashlib.sha256(raw).hexdigest()
        ], strict=True))


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows and all(None not in r and None not in r.values()
                        and r.get("source", r.get("url", "")).startswith("https://") for r in rows)
    return rows


def audit(folders):
    trials = read("studies.csv")
    assert [r["id"] for r in trials] == IDS
    if folders:
        assert list(extract(folders)) == trials, "Registry input differs from snapshot"
    prev = {r["nct"]: r for r in read("../registrations.csv") if r["nct"] in IDS}
    assert set(prev) == set(IDS[3:])
    for r in trials:
        if r["id"] in prev:
            assert all(r[k] == prev[r["id"]][k] for k in
                       ("sponsor", "updated", "count", "count_type", "sha256"))
        assert r["count_type"] == ("ACTUAL" if r["id"] == "NCT05903690" else "ESTIMATED")
        assert r["source"].endswith(r["id"])
    obs = read("measures.csv")
    values = {r["key"]: Decimal(r["value"]) for r in obs}
    assert len(values) == len(obs) == 23
    awards = [r for r in obs if r["meaning"] == "municipal award"]
    assert {r["key"] for r in awards} == {"TI1", "TI2", "PK1", "PK2"}
    for hospital in ["Tiantan", "PUTH"]:
        subset = [r for r in awards if r["institution"] == hospital]
        assert len(subset) == 2 and all(r["unit"] == "CNY" for r in subset)
        assert sum(values[r["key"]] for r in subset) == 20_000_000
    gap = values["OTHER"] - values["FORM"]
    pct = (gap * 100 / values["OTHER"]).quantize(Decimal("0.1"))
    assert (gap, pct) == (Decimal("6.6"), Decimal("38.4"))
    assert values["SITES"] * values["RATE"] * values["YEARS"] == int(trials[0]["count"]) == 4752
    assert values["GBE"] == int(trials[1]["count"])
    assert values["GBE"] - values["GBW"] == values["GBA"] >= values["GBF"]
    print(f"{len(trials)} registrations, {len(obs)} measures, 4 municipal awards totaling CNY 40m")
    print(f"Contract gap {gap} working days ({pct}%). CHALSR plan 4752. Stroke analysis 21603.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folders", nargs="*", type=Path)
    p.add_argument("--extract", action="store_true", help="print CSV to standard output")
    args = p.parse_args()
    if args.extract:
        import sys
        writer = csv.DictWriter(sys.stdout, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(extract(args.folders))
    else:
        audit(args.folders)
