"""Count each hearing only once per test. Print the auditable witness-level joins."""
import csv
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(value, detail):
    if not value:
        raise ValueError(detail)


def main():
    data = rows("hearings")
    events = {e["hearing"]: e for e in data}
    check(len(events) == len(data), "Duplicate event")
    attendance = Counter()
    speakers = set()
    panel = defaultdict(set)
    grants = rows("funding")
    check(len(grants) == len({r["id"] for r in grants}), "Duplicate funding ID")
    matches = []
    for r in rows("rosters"):
        event, name = r["hearing"],r["name"]
        e = events[event]
        start = date.fromisoformat(e["date"])
        check(name and (event,name) not in speakers, (event,name))
        speakers.add((event,name))
        attendance[event] += 1
        for g in grants:
            if not re.search(g["pattern"], r["affiliation_context"], re.I):
                continue
            if re.search(r"\b(?:former|formerly|previously)\b", r["affiliation_context"], re.I):
                continue
            if start <= date.fromisoformat(g["known_by"]):
                continue
            matches.append(dict(hearing=event, date=e["date"], name=name, organization=g["unit"],
                                category=g["category"], record=g["id"]))
            panel[g["category"]].add(event)
    for k,e in events.items():
        check(attendance[k] == int(e["listed"]) > 0, (k,attendance[k]))
        check(e["roster_url"].startswith("https://"),k)
    check("H119620" not in events and "H111309" not in events, "joint duplicates")
    check(len([r for r in matches if r["hearing"]=="S338785" and r["category"]=="Tallinn"])==3,
          "September replication")
    check(all("Ohm" not in r["name"] and "Saunders" not in r["name"] for r in matches),
          "Wrong center or former employer")
    for r in rows("cases"):
        check(r["stage"] in {"nonappearance","minority","invitation","referral"}, r)
        check(r["source"].startswith("https://"), r)
        if r["stage"]=="nonappearance":
            check(not any(e["date"]==r["date"] and e["chamber"]==r["chamber"]
                          and r["name"].split()[-1].lower() in n.lower().split()
                          for k,n in speakers for e in [events[k]]), r)
    check("H119619" in panel["Tallinn"], "December roster")
    cases = rows("cases")
    print("Invitation research", Counter(r["stage"] for r in cases))
    print("events, listings", len(events),len(speakers))
    core = panel["Tallinn"] | panel["program"]
    broader = core | panel["project"]
    all_links = broader | panel["historical"] | panel["equity"]
    def appearances(categories):
        return {(r["hearing"],r["name"]) for r in matches if r["category"] in categories}
    narrow = appearances({"Tallinn","program"})
    people = {re.sub(r"^(Mr|Dr|Ms)\. ","",n) for k,n in narrow}
    cset = {r["hearing"] for r in matches if r["record"]=="GG"}
    others = {r["hearing"] for r in matches if r["category"] in {"Tallinn","program"} and r["record"]!="GG"}
    print("Core listings, people, CSET hearings, hearings without CSET matches",len(narrow),len(people),len(cset),len(others))
    print("Core panel sizes",Counter(Counter(k for k,n in narrow).values()))
    print("Listings by scope",len(appearances({"Tallinn"})),len(narrow),
          len(appearances({"Tallinn","program","project"})),len(appearances({r["category"] for r in matches})))
    check((len(events),len(speakers),len(core),len(narrow),len(people),len(cset))==(160,622,15,18,17,9),
          "Review the report before changing the snapshot")
    for r in cases:
        if r["stage"] == "nonappearance":
            continue
        surname = r["name"].split()[-1].lower()
        check(any(events[k]["date"] == r["date"] and events[k]["chamber"] == r["chamber"] and
                  surname in n.lower().replace(",", " ").split() for k,n in speakers),r["name"])
    for label, ids in [("Tallinn",panel["Tallinn"]),("program",panel["program"]),
                       ("core",core), ("including project",broader),
                       ("financing sensitivity",all_links)]:
        print(label,len(ids))
    for key,func in [("year",lambda e:e["date"][:4]),("chamber",lambda e:e["chamber"])]:
        for item in sorted(set(map(func,data))):
            group = {k for k,e in events.items() if func(e)==item}
            print(key,item,len(group),sum(attendance[k] for k in group),
                  len(group & panel["Tallinn"]),len(group & core),len(group & broader),len(group & all_links))
    matches.sort(key=lambda r:tuple(r.values()))
    if "--write" in sys.argv:
        with (ROOT / "matches.csv").open("w",encoding="utf-8",newline="") as f:
            out = csv.DictWriter(f,fieldnames=matches[0].keys(),lineterminator="\n")
            out.writeheader()
            out.writerows(matches)
    else:
        check(matches==rows("matches"),"Mismatch. Review before regenerating.")


if __name__=="__main__":
    main()
