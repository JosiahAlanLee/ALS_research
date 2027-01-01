"""Print descriptive counts for the research guide. No network or external packages."""
from collections import defaultdict
from csv import DictReader, DictWriter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "community-pilot/matched/briefings/hearings"
QUAL = BASE / "qualifications"

# Use the same name keys for the publication screen and the roster estimates.
sys.path.insert(0, str(QUAL / "recheck"))
from screen import normalize as person_key  # noqa: E402

INSTITUTE_PATTERNS = (
    ("Center for Security and Emerging Technology", r"Center for Security and Emerging Technology|\bCSET\b"),
    ("Brookings Institution", r"\bBrookings\b"),
    ("American Enterprise Institute", r"American Enterprise Institute"),
    ("Abundance Institute", r"Abundance Institute"),
    ("R Street Institute", r"R Street Institute"),
    ("AI Now Institute", r"AI Now Institute"),
    ("Center for Strategic and International Studies", r"Center for Strategic (?:and|&) International Studies|\bCSIS\b"),
    ("RAND", r"\bRAND\b"),
    ("Special Competitive Studies Project", r"Special Competitive Studies Project"),
    ("Foundation for American Innovation", r"Foundation for American Innovation"),
    ("Cato Institute", r"Cato Institute"),
    ("Competitive Enterprise Institute", r"Competitive Enterprise Institute"),
    ("Electric Power Research Institute", r"Electric Power Research Institute"),
    ("FinRegLab", r"FinRegLab"),
    ("Information Technology and Innovation Foundation", r"Information Technology (?:and|&) Innovation Foundation"),
    ("Institute for Progress", r"Institute for Progress"),
    ("Mercatus Center", r"Mercatus Center"),
    ("Oak Ridge National Laboratory", r"Oak Ridge National Lab"),
    ("Advancing American Freedom", r"Advancing American Freedom"),
    ("AI Futures Project", r"AI Futures Project"),
    ("Allen Institute for Artificial Intelligence", r"Allen Institute for Artificial Intelligence"),
    ("America First Policy Institute", r"America First Policy Institute"),
    ("American Compass", r"American Compass"),
    ("Apollo Research", r"Apollo Research"),
    ("Argonne National Laboratory", r"Argonne National Laboratory"),
    ("Bipartisan Policy Center", r"Bipartisan Policy Center"),
    ("Center for AI and Digital Policy", r"Center for AI and Digital Policy"),
    ("Center for Growth and Opportunity", r"Center for Growth and Opportunity"),
    ("Center for Information Policy Leadership", r"Center for Information Policy Leadership"),
    ("Center for Labor and a Just Economy", r"Center for Labor and a Just Economy"),
    ("Center for Strategic and Budgetary Assessments", r"Center for Strategic and Budgetary Assessments"),
    ("Council on Foreign Relations", r"Council on Foreign Relations"),
    ("Federation of American Scientists", r"Federation of American Scientists"),
    ("Foreign Policy Research Institute / German Marshall Fund", r"Foreign Policy Research Institute"),
    ("Groundwork Collaborative", r"Groundwork Collaborative"),
    ("Health AI Partnership", r"Health AI Partnership"),
    ("Hoover Institution", r"Hoover Institution"),
    ("Hudson Institute", r"Hudson Institute"),
    ("Institute for Security and Technology", r"Institute for Security and Technology"),
    ("METR", r"Model Evaluation and Threat Research|\bMETR\b"),
    ("Mila", r"\bMila\b"),
    ("National Center for Energy Analytics", r"National Center for Energy Analytics"),
    ("Partnership on AI", r"Partnership on AI"),
    ("Sandia National Laboratories", r"Sandia National Laboratories"),
    ("Silverado Policy Accelerator", r"Silverado Policy Accelerator"),
    ("Stimson Center", r"Stimson Center"),
    ("TechFreedom", r"TechFreedom"),
    ("Wilson Center", r"Wilson Center"),
    ("World Economic Forum", r"World Economic Forum"),
    ("Workshop", r"\bWorkshop\b"),
)


def read(path):
    with path.open(encoding="utf-8", newline="") as src:
        return list(DictReader(src))


def key(r):
    return r["hearing"], r["name"]


def canonical_institute(affiliation):
    matches = [label for label, pat in INSTITUTE_PATTERNS if re.search(pat, affiliation, re.I)]
    assert len(matches) == 1, (affiliation, matches)
    return matches[0]


rows = read(QUAL / "classification.csv")
review = read(QUAL / "recheck/review.csv")
assert len(rows) == len(review) == len({key(r) for r in rows}) == 622
assert len({person_key(r["name"]) for r in rows}) == 526
assert all(person_key(r["name"]) and len(person_key(r["name"])[1]) > 1 for r in rows)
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
inst_org_by_key = {key(r): canonical_institute(r["role_or_affiliation"]) for r in inst}
assert set(inst_org_by_key.values()) == {label for label, _ in INSTITUTE_PATTERNS}
assert len({person_key(r["name"]) for r in inst}) == 78
assert len({person_key(r["name"]) for r in inst if key(r) in unit}) == 16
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
    "all excluding Rogue AI hearing": [r for r in rows if r["hearing"] != "S338785"],
}
institute_only_samples = {
    "institute",
    "institute without CSET listings",
    "institute excluding Rogue AI hearing",
}
tiers = {"Tallinn": {"Tallinn"}, "unit": {"Tallinn", "program"},
         "project": {"Tallinn", "program", "project"}, "widest": cats}
table = []
for sample, group in samples.items():
    people = {person_key(r["name"]) for r in group}
    count = len({r["hearing"] for r in group})
    orgs = {inst_org_by_key[key(r)] for r in group} if sample in institute_only_samples else set()
    for tier, filters in tiers.items():
        hits = {key(r) for r in group} & {key(m) for m in links if m["category"] in filters}
        matched_people = {person_key(r["name"]) for r in group if key(r) in hits}
        matched = len({h for h, _ in hits})
        if sample in institute_only_samples:
            matched_orgs = {inst_org_by_key[k] for k in hits}
            org_cols = dict(
                matched_organizations=str(len(matched_orgs)),
                organizations=str(len(orgs)),
                pct_organizations=f"{100*len(matched_orgs)/len(orgs):.1f}",
            )
        else:
            org_cols = dict(matched_organizations="", organizations="", pct_organizations="")
        table.append(dict(
            sample=sample,
            tier=tier,
            matched_listings=str(len(hits)),
            listings=str(len(group)),
            pct_listings=f"{100*len(hits)/len(group):.1f}",
            matched_people=str(len(matched_people)),
            people=str(len(people)),
            pct_people=f"{100*len(matched_people)/len(people):.1f}",
            matched_hearings=str(matched),
            hearings=str(count),
            pct_hearings=f"{100*matched/count:.1f}",
            **org_cols,
        ))

by_org = defaultdict(list)
for r in inst:
    by_org[inst_org_by_key[key(r)]].append(r)

tallinn_keys = {key(m) for m in links if m["category"] in tiers["Tallinn"]}
unit_keys = {key(m) for m in links if m["category"] in tiers["unit"]}
project_keys = {key(m) for m in links if m["category"] in tiers["project"]}
records_by_key = defaultdict(set)
for m in links:
    if m["category"] in tiers["project"]:
        records_by_key[key(m)].add(m["record"])

org_table = []
for org, orows in sorted(by_org.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    okeys = {key(r) for r in orows}
    recs = sorted({rec for k in okeys for rec in records_by_key.get(k, set())})
    org_table.append(dict(
        organization=org,
        listings=str(len(orows)),
        people=str(len({person_key(r["name"]) for r in orows})),
        hearings=str(len({r["hearing"] for r in orows})),
        tallinn_listings=str(len(okeys & tallinn_keys)),
        unit_listings=str(len(okeys & unit_keys)),
        project_listings=str(len(okeys & project_keys)),
        prior_records=",".join(recs),
    ))

assert sum(int(r["listings"]) for r in org_table) == 109
assert len(org_table) == 50
assert sum(int(r["unit_listings"]) > 0 for r in org_table) == 8
assert sum(int(r["project_listings"]) > 0 for r in org_table) == 13

if sys.argv[1:] == ["--write"]:
    with (HERE / "comparisons.csv").open("w", newline="", encoding="utf-8") as out:
        w = DictWriter(out, list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    with (HERE / "institutes.csv").open("w", newline="", encoding="utf-8") as out:
        w = DictWriter(out, list(org_table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(org_table)
assert read(HERE / "comparisons.csv") == table
assert read(HERE / "institutes.csv") == org_table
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
    assert counts == {"research": [50, 1, 3], "with_teams": [53, 2, 4], "career": [67, 2, 6]}[flag]
