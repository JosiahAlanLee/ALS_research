"""Audit the frozen roster and derive counts. Pass --write to refresh the review CSV."""
from collections import Counter
from pathlib import Path
import csv
import sys
from screen import normalize

here = Path(__file__).resolve().parent
core = {"methods", "applied", "evaluation"}
broader = core | {"practice", "contribution", "team"}


def read(filename):
    with (here / filename).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


base = read("../classification.csv")
assert len(base) == 622
assert normalize("Ms. Krutika Kuppalli M.D.") == ("krutika", "kuppalli")
assert normalize("Matthew F. McKnight MPP, MBA") == ("matthew", "mcknight")
assert normalize("Tengyu Ma") == ("tengyu", "ma")
assert all(len(normalize(r["name"])[1]) > 1 for r in base)
evidence = {}
for r in read("evidence.csv"):
    group = r["listings"].split(",")
    assert r["kind"] in broader | {"technical", "stem"}
    assert r["year"] == "?" or 1900 <= int(r["year"]) <= 2026
    assert r["source"].startswith("https://") and r["note"]
    assert base[int(group[0])-1]["name"] == r["name"]
    for n in group:
        assert n not in evidence and 1 <= int(n) <= len(base)
        evidence[n] = r

rows = []
screen = read("screen.csv")
assert len(base) == len(screen)
for b, s in zip(base, screen, strict=True):
    i = b["listing"]
    assert i == s["listing"] and s["name"] == b["name"]
    year = b["date"][:4]
    e = evidence.get(i, {})
    kind = e.get("kind", b["technical_evidence"])
    assert kind != "ml", i
    date = e.get("year", "")
    status = "unresolved" if kind == "unknown" else "other evidence"
    if kind in broader:
        if date == "?":
            status = "undated"
        elif date < year:
            status = "prior"
        elif date == year:
            status = "same year"
        else:
            status = "later"
    r = {k:b[k] for k in ("listing","hearing","date","name","technical_evidence")}
    r.update(kind=kind, evidence_group=e.get("listings",""), timing=status,
             research=int(kind in core and status == "prior"),
             with_teams=int(kind in core | {"team", "contribution"} and status == "prior"),
             career=int(kind in broader), paper_matches=s["paper_matches"],
             grant_ids=s["grant_ids"], prior_support_records=b["prior_support_records"])
    rows.append({k:str(v) for k,v in r.items()})
if sys.argv[1:] == ["--write"]:
    with (here / "review.csv").open("w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
assert rows == read("review.csv")
old = [r for r in rows if r["technical_evidence"] == "unknown"]
assert len(old) == 471
assert len(read("indexes.csv")) == 71
assert sum(int(r["records_parsed"]) for r in read("indexes.csv")) == 177507
assert sum(r["kind"] == "unknown" for r in old) == 376
assert sum(int(r["research"]) for r in old) == 16
assert len({r["evidence_group"] for r in old if r["research"]=="1"}) == 14
assert sum(int(r["paper_matches"]) > 0 for r in old) == 40
assert sum(int(r["paper_matches"]) > 0 for r in rows) == 89
print("Previously unresolved", Counter(r["kind"] for r in old))
print("New research listings", sum(int(r["research"]) for r in old))
print("New research people",len({r["evidence_group"] for r in old if r["research"]=="1"}))
print("Candidate listings",sum(int(r["paper_matches"])>0 for r in rows),
      "previously unresolved",sum(int(r["paper_matches"])>0 for r in old))
assert {r["listing"] for r in rows if r["grant_ids"]} == {"319", "614", "616"}
assert len({g for r in rows for g in r["grant_ids"].split("|") if g}) == 4
for measure in ("research","with_teams","career","methods"):
    sample = [r for r in rows if (r["kind"]=="methods" and r["timing"]=="prior"
              if measure=="methods" else r[measure]=="1")]
    people = {r["evidence_group"] for r in sample}
    expected = {"methods": (35,29,1,2), "research": (61,50,1,3),
                "with_teams": (65,53,2,4), "career": (90,67,2,6)}
    grantees = {r["evidence_group"] for r in sample if r["grant_ids"]}
    institutional = {r["evidence_group"] for r in sample if r["prior_support_records"]}
    assert (len(sample), len(people), len(grantees), len(institutional)) == expected[measure]
    if measure == "research":
        assert grantees == {"616"} and institutional == {"111","420","616"}
        assert Counter(evidence[p.split(",")[0]]["kind"] for p in people) == {
            "methods": 29, "applied": 14, "evaluation": 7}
    print(measure, len(sample),"listings",len(people),"people",
          "grantees", sorted({r["evidence_group"] for r in sample if r["grant_ids"]}),
          "employer match",sorted({r["evidence_group"] for r in sample if r["prior_support_records"]}))
    if measure == "research":
        print("Kinds",Counter(evidence[p.split(",")[0]]["kind"] for p in people))
        print("Research IDs",sorted(int(p.split(",")[0]) for p in people))
