"""Offline audit of the discovery cohort and clinical evidence. Requires Python 3.10+."""
import argparse
import calendar
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from extract import STUDIES

HERE = Path(__file__).resolve().parent


def parse_registry_date(raw: str) -> tuple[date, date, bool]:
    """Parse ClinicalTrials.gov YYYY-MM-DD or YYYY-MM dates into (earliest, latest, is_exact_day)."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        dt = date.fromisoformat(raw)
        return dt, dt, True
    if re.fullmatch(r"\d{4}-\d{2}", raw):
        first = date.fromisoformat(raw + "-01")
        _, last_day = calendar.monthrange(first.year, first.month)
        return first, first.replace(day=last_day), False
    raise ValueError(f"Unsupported ClinicalTrials.gov date format: {raw!r}")


def read(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows and len(rows) == len({tuple(r.values()) for r in rows})
    assert all(None not in row and None not in row.values() for row in rows)
    for r in rows:
        assert r.get("source", r.get("url", "")).startswith("https://") or filename == "projects.csv"
    return rows


def audit(snapshot=None):
    assert parse_registry_date("2025-07") == (date(2025, 7, 1), date(2025, 7, 31), False)
    assert parse_registry_date("2025-07-22") == (date(2025, 7, 22), date(2025, 7, 22), True)
    assert parse_registry_date("2024-02")[1] == date(2024, 2, 29)
    cohort = read("longitude.csv")
    assert len(cohort) == len({r["team"] for r in cohort}) == 20
    assert [r["id"] for r in cohort] == [f"LP{i:02}" for i in range(1, 21)]
    assert {r["announced_gbp"] for r in cohort} == {"100000"}
    total = sum(int(r["announced_gbp"]) for r in cohort)
    assert total == 2_000_000
    assert {r["team"] for r in cohort if r["data_evidence"] == "institution"} == {
        "Decode ALS", "Vanderbilt NeuroCline", "MOSAIC ALS"}
    for field in ("prize_compute_consumption", "trial_sponsor", "new_enrollment"):
        assert {r[field] for r in cohort} == {"unknown"}
    print("Discovery awards", len(cohort), "GBP", total, Counter(r["data_evidence"] for r in cohort))
    cases = read("projects.csv")
    events = read("milestones.csv")
    studies = read("registrations.csv")
    ids = {p["id"] for p in cases}
    assert len(ids) == len(cases) == 12 and ids == {e["id"] for e in events}
    assert all(e["stage"] in {"funding","compute","validation","enrollment","sponsor"}
               and e["observation"] for e in events)
    assert {e["id"] for e in events if e["stage"] == "funding"} >= {
        p["id"] for p in cases if p["funding"] != "unknown"}
    assert {p["id"] for p in cases if p["validation"] == "independent_test"} == {"LIT"}
    links = [(n, p["id"]) for p in cases for n in p["trial_links"].split()]
    assert len(links) == len(dict(links)) == 10
    assert dict(links) == dict(STUDIES, ISRCTN83178718="LIT")
    assert len(studies) == len(STUDIES) == 9
    assert {r["nct"]:r["project"] for r in studies} == STUDIES
    for r in studies:
        parse_registry_date(r["start"])
        post_dt, _, post_exact = parse_registry_date(r["first_post"])
        upd_dt, _, upd_exact = parse_registry_date(r["updated"])
        assert post_exact and upd_exact and post_dt <= upd_dt
        # The optional registry comparison must also validate the frozen extract.
        assert r["sponsor"] and upd_dt <= date(2026, 12, 31)
        assert r["start_type"] in ("ACTUAL","ESTIMATED")
        assert r["count_type"] in ("ACTUAL","ESTIMATED")
        assert int(r["count"]) > 0 and r["results"] == "0"
        assert re.fullmatch("[a-f0-9]{64}", r["sha256"])
        assert r["url"].endswith("/" + r["nct"])
    actual = {r["nct"]: int(r["count"]) for r in studies if r["count_type"] == "ACTUAL"}
    assert actual == {"NCT06008249":88, "NCT05903690":6, "NCT06215755":54}
    assert {r["nct"] for r in studies if r["start_type"] == "ACTUAL"
            and parse_registry_date(r["start"])[1] < date(2026, 5, 1)
            and r["locations"] == "China"} == {
                "NCT05923905","NCT05903690","NCT06556394"}
    print("Separate case histories", len(cases), "milestones", len(events))
    print("ClinicalTrials.gov", Counter(r["count_type"] for r in studies))
    for r in studies:
        if r["start_type"] == "ACTUAL":
            start_min, start_max, exact = parse_registry_date(r["start"])
            post_dt, _, _ = parse_registry_date(r["first_post"])
            if exact:
                lag = (post_dt - start_min).days
                print(r["nct"], "first posting minus reported start (days)", lag)
            else:
                min_lag = (post_dt - start_max).days
                max_lag = (post_dt - start_min).days
                print(r["nct"], "first posting minus reported start (month-precision days)",
                      f"{min_lag}..{max_lag}")
    if snapshot:
        data = json.loads(snapshot.read_text(encoding="utf-8"))
        base = data["records"]
        for r in studies:
            b = base[r["nct"]]
            assert (r["status"], r["updated"], r["first_post"], int(r["results"])) == (
                b["status"], b["updated"], b["first"], int(b["results"])), r["nct"]
        print("Matched registry release", data["dataTimestamp"], len(base), "records")
        for term in ["gefitinib", "risperidone", "ben34712"]:
            hits = [n for n,r in base.items() if term in re.sub("[^a-z0-9]", "",
                    (r["title"]+" "+" ".join(i["name"] for i in r["interventions"])).lower())]
            print("Title or intervention", term, hits)
            if data["dataTimestamp"].startswith("2026-12-29"):
                assert not hits


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--registry", type=Path, help="Compare with parent ALS registry snapshot")
    audit(parser.parse_args().registry)
