"""Check the frozen transcriptions, role denominators and money arithmetic."""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert all(None not in row and None not in row.values() for row in rows)
    assert len(rows) == len({tuple(r.values()) for r in rows})
    return rows


def by_name(rows):
    indexed = {r["name"]: r for r in rows}
    assert len(indexed) == len(rows) and "" not in indexed
    return indexed


def share(rows):
    return sum(r["sector"] == "commercial" for r in rows), len(rows)


original = read("../workshops.csv")
duke = by_name(read("duke.csv"))
speakers = {r["name"] for r in original if r["agenda"] == "2022"
            and r["role"] in ("initial", "response")}
assert speakers <= duke.keys()
assert Counter(r["sector"] for r in duke.values()) == dict(commercial=12, research=7, regulator=15)
assert share([duke[n] for n in speakers]) == (5, 7)
assert all(duke[n]["sector"] != "regulator" for n in speakers)
assert share([r for r in duke.values() if r["sector"] != "regulator"]) == (12, 19)
for sector in ("commercial", "research", "regulator"):
    names = {n for n, r in duke.items() if r["sector"] == sector}
    print("Duke", sector, len(names & speakers), "/", len(names))

pqri = list(by_name(read("pqri.csv")).values())
planners = [r for r in pqri if r["organizer"] == "1"]
mods = [r for r in pqri if r["moderates_session"]]
talks = [r for r in pqri if r["talk_session"]]
assert share(planners) == (4, 14) and share(mods) == (3, 3)
assert all(r in planners for r in mods)
assert {r["moderates_session"] for r in mods} == {"2", "3", "4"}
technical = [r for r in talks if r["talk_session"] != "1"]
assert share(technical) == (5, 8) and share(talks) == (5, 11)
print("PQRI planning", Counter(r["sector"] for r in planners), "technical", share(technical))

authors = set(by_name(read("report-authors.csv")))
assert len(authors) == 9
for year, agenda, main, all_roles in (
    ("2024", [r for r in original if r["agenda"] == "2024"], (9, 13), (11, 28)),
    ("2025", read("ctti-2025.csv"), (7, 12), (8, 27)),
):
    assert all(r["agenda"] == year for r in agenda)
    presenters = [r for r in agenda if r["role"] == "presenter"]
    assert {r["session"] for r in presenters} == set("1234")
    names = set(by_name(presenters))
    assert share(presenters) == main and share(agenda) == all_roles
    if year == "2024":
        assert not names & authors
        assert len({r["name"] for r in agenda} & authors) == 5
    else:
        assert "Michelle Longmire" in names and "Ali Farhadi" not in names
        assert sum(r["sector"] == "trade" for r in agenda) == 1
    print("CTTI", year, main, "all", all_roles, Counter(r["sector"] for r in presenters))

dhac = by_name(read("dhac.csv"))
assert Counter(r["role"] for r in dhac.values()) == dict(
    temporary=8, chair=1, consumer=1, industry=1, voting=4)
assert all(int(r["voting_under_2023_notices"]) == (r["role"] in {"chair","consumer","voting"})
           for r in dhac.values())
print("DHAC", len(dhac), "listed panelists,", sum(int(r["voting_under_2023_notices"])
                                                  for r in dhac.values()), "voting roles")

money = read("economics.csv")
data = {r["id"]: r for r in money}
assert len(data) == len(money) == 11 and all(r["source"].startswith("https://") for r in money)


def pair(first, second):
    a, b = data[first], data[second]
    for k in ("case", "measure", "unit", "scope"):
        assert a[k] == b[k]
    return Decimal(a["value"]), Decimal(b["value"])


assert sum(pair("r22", "r23")) == Decimal("4.5")
assert sum(pair("s23", "s24")) == Decimal("468.157")
for a, b, expected in (("c09", "c11", "16.93"), ("o09", "o11", "5.36")):
    before, after = pair(a, b)
    ratio = round(after / before, 2)
    assert ratio == Decimal(expected)
    print(data[a]["measure"], "2011 / 2009", ratio)
print("All checks passed.")
