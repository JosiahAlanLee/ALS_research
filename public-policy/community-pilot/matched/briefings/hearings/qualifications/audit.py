"""Reconcile the hand-coded witness evidence with the frozen congressional roster."""
import csv
import sys
from pathlib import Path
from collections import Counter, defaultdict

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here / "recheck"))
from screen import normalize  # noqa: E402


def read(name):
    with (here / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


roster = read("../rosters.csv")
hearings = {r["hearing"]: r for r in read("../hearings.csv")}
records = defaultdict(set)
for match in read("../matches.csv"):
    if match["category"] in {"program", "Tallinn"}:
        records[match["hearing"], match["name"]].add(match["record"])

rows = read("classification.csv")
assert len(rows) == len(roster) == 622 and len(hearings) == 160
narrow = {}
profiles = {}
by_person_tech = {}
events = set()
for i, (r, orig) in enumerate(zip(rows, roster, strict=True), 1):
    h, name = r["hearing"], r["name"]
    assert str(i) == r["listing"] and (h, name) == (orig["hearing"], orig["name"]), i
    assert r["role_or_affiliation"] == orig["affiliation_context"], i
    assert r["date"] == hearings[h]["date"] and r["roster_url"] == hearings[h]["roster_url"], i
    assert r["professional_setting"] and r["policy_or_advocacy_context"], i
    assert r["technical_evidence"] in {"ml", "technical", "stem", "unknown"}, i
    person_key = normalize(name)
    assert person_key, i
    assert by_person_tech.setdefault(person_key, r["technical_evidence"]) == r["technical_evidence"], (i, name)
    if r["technical_evidence"] != "unknown":
        assert r["career_source"].startswith("https://"), i
    if r["publication_evidence"] != "unverified":
        assert r["work_source"].startswith("https://"), i
    key = r["profile_id"]
    if key:
        assert rows[int(key) - 1]["profile_id"] == key and r["career_detail"], i
        evidence = tuple(r[k] for k in ("technical_evidence", "career_detail", "selected_work", "work_source"))
        assert profiles.setdefault(key, evidence) == evidence, i
    assert r["prior_support_records"] == ",".join(sorted(records.get((h, name), set()))), i
    if r["prior_support_records"]:
        assert key and r["selected_work"] and r["work_source"], i
        narrow[key] = r["technical_evidence"]
        events.add(h)
assert (len(events), len(records), len(narrow)) == (15, 18, 17)
assert Counter(narrow.values()) == {"ml": 6, "technical": 3, "stem": 1, "unknown": 7}
assert {int(k) for k, v in narrow.items() if v == "ml"} == {27, 111, 240, 420, 614, 616}
assert len(profiles) == 40 and sum(bool(r["profile_id"]) for r in rows) == 54
assert sum(r["technical_evidence"] != "unknown" for r in rows) == 151
assert sum(r["publication_evidence"] != "unverified" for r in rows) == 148
assert sum(bool(r["selected_work"]) for r in rows) == 86
ties = read("connections.csv")
for event in ties:
    r = rows[int(event["listing"]) - 1]
    assert event["person"].split()[-1] in r["name"] and event["source"].startswith("https://")
    print(event["person"], event["relationship"], event["year"], "listing", r["date"])
print("Listings by setting", Counter(r["professional_setting"] for r in rows))
print("Listings by technical evidence", Counter(r["technical_evidence"] for r in rows))
print("Publication evidence", sum(r["publication_evidence"] != "unverified" for r in rows))
print("Named work", sum(bool(r["selected_work"]) for r in rows))
print("Expanded profiles", len(profiles), "covering", sum(bool(r["profile_id"]) for r in rows), "listings")
print("Main comparison", len(events), "hearings,", len(records), "listings,", len(narrow), "people", Counter(narrow.values()))
