"""Recompute the study from the roster and coded evidence. No network access."""
from pathlib import Path
import csv
import hashlib
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "community-pilot/matched/briefings/hearings"
ROOT = BASE / "qualifications"
PATTERN = re.compile(r"""existen[tс]ial|ex[ti�]{1,3}nc[ti�]{0,2}on|extinct|annihilat|catastroph|cataclysm|civilization|doomsday|x.risk\b|rogue ai|super.intelligen|superintelligen|misalign|uncontrollab|(?:loss of|lose|losing) (?:human )?control|destroy (?:all )?human|humanity.{0,32}(?:survival|perish|end|threat)|end of (?:the world|humanity)|wipe out|runaway ai|ai takeover|risk of death to all|pause (?:the )?(?:development|training)|pause giant|recursive self|disempowerment|effective altruism|longtermis|p\(doom\)|human race|kill us all|eradicate humanity|escape (?:our |human )?control|end human life|loss.of.control|evading human control|survival of humanity|destroy humanity|global catastrophe|humanity.s future|human survival|escape human control|human species|extinction|permanent.{0,24}disempower""", re.I)


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def emit(name, rows):
    path = HERE / name
    if "--write" in sys.argv:
        with path.open("w", newline="", encoding="utf8") as f:
            w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    assert read(path) == [{k: str(v) for k,v in r.items()} for r in rows], name


def normalize(s):
    s = unicodedata.normalize("NFKC", s)
    return " ".join(re.sub(r"(\w)-\s*\n(\w)", r"\1\2", s).split())


def extract(cache):
    records = {}
    for folder in ["house", "joint", "backup", "add", "late"]:
        directory = cache / folder
        for index in (["index.csv", "supp.csv"] if folder == "house" else ["index.csv"]):
            for ref in read(directory / index):
                n = int(ref["listing"])
                assert n not in records
                raw = (directory / ref["text"]).read_text(errors="replace")
                t = normalize(raw)
                assert len(t) > 550
                records[n] = dict(source=ref["url"], characters=len(t),
                                  sha256=hashlib.sha256(t.encode()).hexdigest(),
                                  candidates=len(list(PATTERN.finditer(t))))
    return records


def pct(x, n):
    return f"{100*x/n:.2f}" if n else ""


def summarize(group, rr):
    available = [r for r in rr if r["code"] != "unavailable"]
    c = sum(r["code"] == "central" for r in available)
    e = c + sum(r["code"] == "explicit" for r in available)
    m = len(rr) - len(available)
    return dict(group=group, roster=len(rr), screened=len(available), unavailable=m,
                central=c, central_pct=pct(c,len(available)), explicit_including_central=e,
                explicit_pct=pct(e,len(available)), control_separate=sum(r["code"] == "control" for r in rr),
                central_floor_pct=pct(c,len(rr)), central_ceiling_pct=pct(c+m,len(rr)),
                explicit_floor_pct=pct(e,len(rr)), explicit_ceiling_pct=pct(e+m,len(rr)))


def main():
    roster = read(ROOT / "recheck/review.csv")
    hearings = read(BASE / "hearings.csv")
    roles = read(ROOT / "classification.csv")
    decisions = read(HERE / "readings.csv")
    labels = {int(r["listing"]):r["code"] for r in decisions}
    assert len(labels) == len(decisions)
    assert set(labels.values()) == {"explicit","central","skeptical","reported","other","control"}
    assert len(roster) == len(roles) == 622 and len(hearings) == 160
    if "--cache" in sys.argv:
        data = extract(Path(sys.argv[sys.argv.index("--cache")+1]))
    else:
        data = {int(r["listing"]):r for r in read(HERE / "statements.csv") if r["source"]}
    assert set(labels) <= set(data) <= set(range(1,623))
    output = []
    for n,(r,role) in enumerate(zip(roster,roles),1):
        assert str(n) == r["listing"] == role["listing"] and role["name"] == r["name"]
        d = data.get(n,{})
        if d:
            assert re.fullmatch("[a-f0-9]{64}",d["sha256"]) and d["source"].startswith("https://")
            code = labels.get(n, "other_hit" if int(d["candidates"]) else "no_hit")
            if n in labels:
                assert int(d["candidates"]) > 0, n
        else:
            code = "unavailable"
        output.append(dict(listing=n, hearing=r["hearing"], date=r["date"], witness=r["name"],
                           published_ml=r["research"], evidence_group=r["evidence_group"],
                           institute=int(role["professional_setting"] == "research or policy institute"),
                           unit_support=r["prior_support_records"], code=code,
                           **{k:d.get(k,"") for k in ["source","characters","sha256","candidates"]}))
    emit("statements.csv",output)
    panels = []
    for h in hearings:
        group = [r for r in output if r["hearing"] == h["hearing"]]
        assert len(group) == int(h["listed"])
        panels.append(dict(date=h["date"],chamber=h["chamber"],title=h["title"],event=h["event_url"],
                           **summarize(h["hearing"],group)))
    assert sum(p["roster"] for p in panels)==622 and all(p["screened"] for p in panels)
    emit("panels.csv",panels)
    ml = [r for r in output if r["published_ml"]=="1"]
    support = [r for r in output if r["unit_support"]]
    same = {r["hearing"] for r in support if r["source"]}
    panel = "S20230725Russell"
    groups = {"all":output, "published ML":ml,
              "published ML excluding July 2023 panel":[r for r in ml if r["hearing"]!=panel],
              "other or unresolved":[r for r in output if r not in ml],
              "institute":[r for r in output if r["institute"]],
              "unit support":support,
              "other seats on panels with a screened unit match":[r for r in output if r["hearing"] in same and not r["unit_support"]],
              "no unit match":[r for r in output if not r["unit_support"]],
              "2024":[r for r in output if r["date"][:4]=="2024"],
              "House":[r for r in output if r["hearing"].startswith("H")],
              "Senate":[r for r in output if r["hearing"].startswith("S")],
              "Joint":[r for r in output if r["hearing"].startswith("J")]}
    summary=[summarize(k,v) for k,v in groups.items()]
    emit("comparisons.csv",summary)
    for x in summary:
        print(x["group"],x["screened"],x["central"],x["explicit_including_central"],x["control_separate"])
    print("Incomplete, central, explicit panels", *(sum(bool(p[k]) for p in panels)
          for k in ["unavailable","central","explicit_including_central"]))
    for code in ("central","explicit","control"):
        print(code,[r["listing"] for r in ml if r["code"]==code])
    print("ML groups",len({r["evidence_group"] for r in ml if r["source"]}))


if __name__=="__main__":
    main()
