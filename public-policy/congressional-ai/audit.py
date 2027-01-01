"""Print descriptive counts for the research guide. No network or external packages."""
from csv import DictReader, DictWriter
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "community-pilot/matched/briefings/hearings"
QUAL = BASE / "qualifications"


def read(path):
    with path.open(encoding="utf-8", newline="") as src:
        return list(DictReader(src))


def key(r):
    return r["hearing"], r["name"]


rows = read(QUAL / "classification.csv")
review = read(QUAL / "recheck/review.csv")
assert len(rows) == len(review) == len({key(r) for r in rows}) == 622
assert all(key(x) == key(y) and x["listing"] == y["listing"] for x, y in zip(rows, review))
links = read(BASE / "matches.csv")
cats = {"Tallinn", "program", "project", "historical", "equity"}
assert {r["category"] for r in links} == cats
unit = {key(r) for r in links if r["category"] in {"Tallinn", "program"}}
assert unit == {key(r) for r in rows if r["prior_support_records"]}
cset = {key(r) for r in links if r["record"] == "GG"}
assert len(cset) == 9
institute = "research or policy institute"
inst = [r for r in rows if r["professional_setting"] == institute]
extended = [r for r in rows if r["professional_setting"] in
            {institute, "education", "civic or service organization"}]
samples = {
    "all": rows,
    "institute": inst,
    "other settings": [r for r in rows if r["professional_setting"] != institute],
    "institute plus education and civic": extended,
    "institute without CSET listings": [r for r in inst if key(r) not in cset],
    "institute excluding Rogue AI hearing": [r for r in inst if r["hearing"] != "S338785"],
    "Rogue AI": [r for r in rows if r["hearing"] == "S338785"],
    "all excluding Rogue AI hearing": [r for r in rows if r["hearing"] != "S338785"]
}
tiers = {"Tallinn": {"Tallinn"}, "unit": {"Tallinn", "program"},
         "project": {"Tallinn", "program", "project"}, "widest": cats}
table = []
for sample, group in samples.items():
    for tier, filters in tiers.items():
        hits = {key(r) for r in group} & {key(m) for m in links if m["category"] in filters}
        count = len({r["hearing"] for r in group})
        matched = len({h for h, _ in hits})
        table.append(dict(sample=sample, tier=tier, matched_listings=str(len(hits)),
                          listings=str(len(group)), pct_listings=f"{100*len(hits)/len(group):.1f}",
                          matched_hearings=str(matched), hearings=str(count),
                          pct_hearings=f"{100*matched/count:.1f}"))

if sys.argv[1:] == ["--write"]:
    with (HERE / "comparisons.csv").open("w", newline="", encoding="utf-8") as out:
        w = DictWriter(out, list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)
assert read(HERE / "comparisons.csv") == table
for line in table:
    if line["tier"] == "unit" or line["sample"] in ("all", "institute"):
        print(*line.values())
statements = read(HERE / "testimony.csv")
lookup = {r["listing"]: r for r in rows if r["hearing"] in {"S338785", "S20240917Toner"}}
assert len(lookup) == len(statements) == 9
assert {r["listing"] for r in statements} == set(lookup)
for r in statements:
    assert r["witness"] == lookup[r["listing"]]["name"]
    assert r["source"].endswith(".pdf") and ".senate.gov/" in r["source"]
assert sum(int(r["usd"]) for r in read(BASE.parent / "selection/support.csv")) == 770000
for flag in ("research", "with_teams", "career"):
    group = [r for r in review if r[flag] == "1"]
    counts = [len({r["evidence_group"] for r in group if r[field]})
              for field in ("evidence_group", "grant_ids", "prior_support_records")]
    print(flag, len(group), counts)
    assert counts == {"research":[50,1,3], "with_teams":[53,2,4], "career":[67,2,6]}[flag]
