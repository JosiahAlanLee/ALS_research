"""Rebuild the hearing and roster extracts after collect.py and screen.py."""
from collections import defaultdict
from pathlib import Path
import csv
import re
from screen import CACHE, HOUSE, candidates, roster, table, clean, house

DROP = {
    "108773", "116082", "116940", "118046", "118179", "118554", "119119", "119420", "119491",
    "111309", "113943", "114739", # markups
    "119620", # same joint hearing as 119619
}
DIGEST = list(dict.fromkeys(candidates()))
events = {}
appear = []
notes = []


def rows(name):
    with open(name, encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))


def add(key, day, body, title, link, people, roster_url=None):
    if key in events:
        raise ValueError(key)
    title = title.strip(' "“”')
    events[key] = (key, day, body, title, link, roster_url or link, len(people))
    for n, j in people:
        appear.append((key, n.strip().replace("Ben Buchanan Ben Buchanan","Ben Buchanan"), j.strip().rstrip(";, ")))


def title(x):
    topic = re.split(r", (?:after |upon )?receiving testimony|\. Testimony|, with testimony", x)[0]
    label = re.split(r"(?:hearing|hearings) to examine ",topic)[-1].strip()
    return label[:1].upper()+label[1:]


def from_digest():
    for line in Path("speakers.txt").read_text().splitlines():
        if not line:
            continue
        names = line.split("|")
        matches = [r for r in DIGEST if all(n in r[3] for n in names)]
        if len({(m[0],m[3]) for m in matches}) != 1:
            raise ValueError(line)
        day, body, link, text = matches[0]
        if "Joint Economic Committee" in text:
            body = "Joint"
        start = text.index(names[0])
        roster_text = text[start:]
        people = []
        for i,n in enumerate(names):
            raw = roster_text.partition(n)[2].lstrip(" ,")
            if i+1 < len(names):
                raw = raw.partition(names[i+1])[0]
            job = re.sub(r"[,;]?(?: and)?$","", raw.strip()).strip()
            if n == "William Saunders":
                job = "Formerly OpenAI (see Senate Judiciary roster)"
            people.append((n,job))
        key = ("J" if body=="Joint" else "S")+day.replace("-","")+names[0].split()[-1]
        add(key,day,body,title(text),link,people)


def from_house():
    # Clerk calendars retain superseded dates. Keep the final occurrence per event.
    latest = {}
    for r in sorted(rows("clerk.csv"), key=lambda x:x["date"]):
        k = r["event"]
        if k in latest:
            notes.append((latest[k]["date"],k,"earlier calendar listing",latest[k]["title"][:120]))
        latest[k] = r
    for k,r in latest.items():
        if k in DROP:
            why = "duplicate joint hearing" if k in {"119620","111309"} else "non-hearing"
            if k=="108773":
                why="duplicate subject and panel. Digest records December 11"
            notes.append((r["date"], k, why, r["title"][:120]))
            continue
        day = r["date"]
        title = r["title"]
        people = list(roster(k))
        link = HOUSE+"ByEvent.aspx?EventID="+k
        source = link
        if k == "119165":
            source = "https://chinaselectcommittee.house.gov/committee-activity/hearings/china-s-campaign-to-steal-america-s-ai-edge"
            people = [("Dmitri Alperovitch","Silverado Policy Accelerator"),
                      ("Yusuf Mahmood","America First Policy Institute"),
                      ("Kyle Chan","John L. Thornton China Center at Brookings")]
        if k == "116707":
            source = next(u for d,c,u,s in DIGEST if d==day and "Clocker" in s)
            people = [("Hugh Halpern","Government Publishing Office"),("Judith Conklin","Library of Congress"),
                      ("John Clocker","House Chief Administrative Office"),("Taka Ariga","Government Accountability Office")]
        if k == "114828":
            source = next(u for d,c,u,s in DIGEST if d==day and "Department of Defense" in s)
            people = [(n,"Department of Defense") for n in ("John Sherman","Kelly Fletcher","Margaret Palmieri")]
        if not people:
            print("EMPTY", k,day,title[:50])
        add("H"+k,day,"House",title,link,people,source)


def from_senate():
    grouped=defaultdict(list)
    for line in Path("senate-names.txt").read_text().splitlines():
        names=line.split("|")
        results=[q for q in DIGEST if q[0]>="2025" and all(n in q[3] for n in names)]
        if not results:
            raise ValueError(line)
        day,c,url,summary=results[0]
        event,=[e for e in rows("senate-events.csv") if e["date"]==("2026-12-17" if day=="2026-12-18" else day)
                and (day!="2026-07-29" or ("workplace" in e["title"])==(names[0]=="Ken Clark"))]
        for i,name in enumerate(names):
            job=summary.partition(name)[2].lstrip(" ,")
            if i+1<len(names):
                job=job.partition(names[i+1])[0]
            job=re.sub(r"[,;]?(?: and)?$","",job).strip()
            grouped[event["event_id"]].append(dict(name=name,organization=job,url=url))
    for r in rows("senate-events.csv"):
        key=r["event_id"]
        rr=grouped[key]
        if not rr:
            print("EMPTY",key)
        add("S"+key, r["date"],"Senate",r["title"],r["url"],
            [(w["name"],w["organization"]) for w in rr],rr[0]["url"] if rr else None)


if __name__ == "__main__":
    from_house()
    from_digest()
    from_senate()
    table("hearings","hearing,date,chamber,title,event_url,roster_url,listed",sorted(events.values(),key=lambda e:(e[1],e[0])))
    table("rosters","hearing,name,affiliation_context",sorted(appear))
    table("clerk-exclusions","date,event,reason,title_fragment",sorted(notes))
    print(len(events),len(appear))
