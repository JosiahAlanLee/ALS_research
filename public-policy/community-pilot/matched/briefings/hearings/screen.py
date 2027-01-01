"""Extract hearing candidates from Daily Digest entries and House Clerk calendars."""
import csv
import datetime as dt
import gzip
import html
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from collect import CACHE, get
HOUSE = "https://docs.house.gov/Committee/Calendar/"
AI = re.compile(r"\b(?:A\.?I\.?s?|artificial intelligence|machine learning|deep[ -]?fakes?|chatgpt|AGI|generative (?:models?|agents?)|large language models?|super[ -]?intelligence|neural networks?|deep learning|foundation models?|DeepSeek|chatbots?|CAISI|LLMs?|GPT-?\d*|frontier models?|synthetic media|algorithmic (?:bias|discrimination|accountability)|automated decision[- ]making)\b", re.I)


def clean(s):
    return " ".join(html.unescape(re.sub("<[^>]*>", " ", s)).split())


def digest():
    for path in sorted(CACHE.glob("CREC-*.gz")):
        if ".htm." in path.name:
            continue
        issue = path.stem
        date = issue[5:15]
        xml = gzip.decompress(path.read_bytes()).decode()
        for block in xml.split('<relatedItem type="constituent"')[1:]:
            title = re.search("<title>Daily Digest/([^<]+)</title>", block)
            if not title or not re.search(r"(House|Senate|Joint).*Committee Meetings", title[1], re.I):
                continue
            link = re.search(r'https://www.govinfo.gov/content/pkg/[^"<>]+/html/[^"<>]*-PgD[^"<>]*\.htm', block)
            if not link:
                continue
            f = CACHE / (link[0].split("/")[-1]+".gz")
            if not f.exists():
                continue
            text = gzip.decompress(f.read_bytes()).decode()
            text = re.sub(r"\[\[Page [^]]+\]\]", "", text)
            text = html.unescape(re.sub("<[^>]*>", "", text))
            yield date, title[1].split()[0], link[0], text


def candidates():
    for date, chamber, source, body in digest():
        if not AI.search(" ".join(body.split())):
            continue
        # Digest items start with a run of uppercase heading lines.
        lines = [line.strip() for line in body.splitlines() if line.strip()]
        groups = []
        for line in lines:
            if not groups or (line.isupper() and not groups[-1][-1].isupper()):
                groups.append([])
            groups[-1].append(line)
        for group in groups:
            item = " ".join(group)
            if AI.search(item):
                yield date, chamber, source, item


def calendar(day):
    date = dt.date.fromisoformat(day)
    name = date.strftime("%m%d%Y")
    data = get(HOUSE + "ByDay.aspx?DayID="+name, "day"+day, b"byday.aspx")
    for key, label in re.findall(r'ByEvent.aspx\?EventID=(\d+)"[^>]*>(.*?)</a>', data, re.S):
        title = clean(label)
        if AI.search(title):
            yield day, key, title


def house(key):
    url = HOUSE+"ByEvent.aspx?EventID="+key
    return get(url, "event"+key, b"previewpanel")


def roster(key):
    for item in house(key).split('class="witnessPanel"')[1:]:
        name = re.search(r"<strong>(.*?)</strong>",item,re.S)
        job = re.search(r"<small[^>]*>(.*?)</small>",item,re.S)
        if name:
            yield clean(name[1]), clean(job[1]) if job else ""


def clerk(when):
    return list(calendar(when))


def table(name, cols, items):
    with open(name+".csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(cols.split(","))
        w.writerows(items)


def run():
    # Check all weekdays, including field hearings on nonsitting dates.
    first = dt.date(2016,1,1)
    end = dt.date(2027,1,1)
    days = {day.isoformat() for i in range((end-first).days)
            if (day := first+dt.timedelta(days=i)).weekday()<5}
    days.update(d for d,c,u,b in digest() if c=="House" and re.search(
        r"(?:held|entitled|testimony|convened|conducted| a hearing)", b, re.I))
    days = sorted(days)
    table("digest","date,chamber,url,summary",candidates())
    with ThreadPoolExecutor(max_workers=3) as pool:
        events = [row for rows in pool.map(clerk,days) for row in rows]
        table("clerk","date,event,title",events)
        list(pool.map(house, sorted({e[1] for e in events})))
    print(len(days),len(events))


if __name__=="__main__":
    run()
