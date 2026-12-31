"""Build a dated ALS registry census or compare it to the previous successful scan."""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import time
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HEADERS = {"User-Agent": "ALS-Research-Tracker/1.1 (+https://github.com/JosiahAlanLee/ALS_research)"}

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "als-registry.json"
API = "https://clinicaltrials.gov/api/v2/"
WEB = "https://clinicaltrials.gov/study/"
ACTIVE = ("RECRUITING", "ENROLLING_BY_INVITATION", "ACTIVE_NOT_RECRUITING")
PLANNED = "NOT_YET_RECRUITING"
STATUSES = {*ACTIVE, PLANNED, "SUSPENDED", "COMPLETED", "TERMINATED", "WITHDRAWN", "UNKNOWN"}
TYPES = ("DRUG", "BIOLOGICAL", "GENETIC")
TERMS = 'ALS OR "Amyotrophic Lateral Sclerosis" OR "Lou Gehrig" OR "Motor Neuron Disease" OR "Motor Neurone Disease" OR MND'
FILTER = "AREA[StudyType]INTERVENTIONAL AND (" + " OR ".join(
    "AREA[InterventionType]" + kind for kind in TYPES
) + ")"


def get(path):
    for attempt in range(3):
        try:
            with urlopen(Request(API + path, headers=HEADERS), timeout=45) as response:
                return json.load(response)
        except URLError as error:
            if attempt == 2 or getattr(error, "code", 500) in (400, 403, 404):
                raise
            time.sleep(2 ** attempt)


def pages(params, fetch=get):
    seen, tokens = set(), set()
    total = None
    query = dict(params, countTotal="true", pageSize=200)
    while True:
        page = fetch("studies?" + urlencode(query))
        if total is None:
            total = page["totalCount"]
        if page.get("totalCount", total) != total or not page["studies"]:
            raise ValueError("Empty or inconsistent registry page")
        for study in page["studies"]:
            key = study["protocolSection"]["identificationModule"]["nctId"]
            if key in seen or not re.fullmatch(r"NCT\d{8}", key):
                raise ValueError(f"Duplicate or invalid study {key}")
            seen.add(key)
            yield key, study
        token = page.get("nextPageToken")
        if not token:
            break
        if token in tokens:
            raise ValueError("Repeated registry page token")
        tokens.add(token)
        query["pageToken"] = token
    if len(seen) != total:
        raise ValueError(f"Expected {total} records, received {len(seen)}")


FIELDS = ("NCTId,BriefTitle,OfficialTitle,Condition,OverallStatus,InterventionType,"
          "InterventionName,LastUpdatePostDate,ResultsFirstPostDate,Phase,HasResults,"
          "StudyFirstPostDate,StudyType,DesignPrimaryPurpose,StatusVerifiedDate")
SEARCH = " OR ".join(f"AREA[{field}]({TERMS})" for field in ("Condition", "BriefTitle", "OfficialTitle"))
ALS = re.compile(r"\bamyotrophic[\s,-]+lateral[\s,-]+sclerosis|\bALS\b(?!-L1023)|\bLou Gehrig", re.I)
# Two title collisions: transplant conditioning and the German word 'als'.
COLLISIONS = {"NCT00750126", "NCT03651661"}


def extract(key, study):
    p = study["protocolSection"]
    ident = p["identificationModule"]
    status = p["statusModule"]
    design = p["designModule"]
    drugs = [x for x in p["armsInterventionsModule"]["interventions"] if x["type"] in TYPES]
    if (not drugs or design["studyType"] != "INTERVENTIONAL" or
            status["overallStatus"] not in STATUSES or type(study["hasResults"]) is not bool):
        raise ValueError(f"Unexpected registry fields for {key}")
    conditions = p["conditionsModule"]["conditions"]
    titles = [ident["briefTitle"], ident.get("officialTitle", "")]
    match = any(ALS.search(text) for text in conditions + titles) and key not in COLLISIONS
    purpose = design.get("designInfo", {}).get("primaryPurpose", "")
    if all(x["type"] == "GENETIC" for x in drugs) and purpose != "TREATMENT":
        match = False
    return dict(
        scope="ALS" if match else "review", title=titles[0], conditions=conditions,
        phase=design.get("phases", []), purpose=purpose,
        interventions=drugs, status=status["overallStatus"], verified=status.get("statusVerifiedDate", ""),
        first=status["studyFirstPostDateStruct"]["date"], updated=status["lastUpdatePostDateStruct"]["date"],
        results=study["hasResults"], posted=status.get("resultsFirstPostDateStruct", {}).get("date", ""),
    )


def scan():
    stamp = get("version")["dataTimestamp"]
    query = {"query.term": SEARCH, "filter.advanced": FILTER, "fields": FIELDS}
    records = {key: extract(key, study) for key, study in pages(query)}
    if not stamp or get("version")["dataTimestamp"] != stamp:
        raise ValueError("Registry changed during scan. Retry.")
    if not any(r["scope"] == "ALS" and r["status"] in ACTIVE for r in records.values()):
        raise ValueError("No active ALS studies found")
    return {"dataTimestamp": stamp, "query": query, "records": records}


def clean(value):
    return re.sub(r"([\\|*_\[\]~" + chr(96) + r"])", r"\\\1", escape(" ".join(value.split())))


def stale_status(verified, stamp):
    """Compare at the precision supplied. Feb 29 uses Feb 28 in the prior year."""
    from datetime import date
    if not verified:
        return True
    day = date.fromisoformat(stamp[:10])
    if len(verified) == 7:
        return verified < f"{day.year - 1:04d}-{day.month:02d}"
    try:
        cutoff = day.replace(year=day.year - 1)
    except ValueError:
        cutoff = day.replace(year=day.year - 1, day=28)
    return date.fromisoformat(verified) < cutoff


def render(data):
    stamp = data["dataTimestamp"][:10]
    rows = data["records"]
    als = {k: r for k, r in rows.items() if r["scope"] == "ALS"}
    counts = Counter(r["status"] for r in als.values())
    active = [r for r in als.values() if r["status"] in ACTIVE]
    with_results = sum(r["results"] for r in active)
    review = {k: r for k, r in rows.items() if r["scope"] == "review" and r["status"] in (*ACTIVE, PLANNED)}
    lines = [
        "# ALS drug, biological and genetic trials",
        "", "[Evidence ledger](ai-drug-discovery-ledger.md) · [All records (JSON)](als-registry.json) · [Methods and refresh](registry.md)",
        "", f"ClinicalTrials.gov data dated **{stamp}**. **{len(active)} active studies** include "
        f"{counts['RECRUITING']} recruiting, {counts['ENROLLING_BY_INVITATION']} by invitation and "
        f"{counts['ACTIVE_NOT_RECRUITING']} closed to new enrollment. **{with_results}** have posted results. "
        f"Another **{counts[PLANNED]}** have yet to recruit.", "",
        "Counts use registry status, including older entries. † marks status verification missing or over a year old. "
        "Check individual sites before assuming enrollment is open. FB1006 has a [known discrepancy](ai-drug-discovery-ledger.md#trial-register).",
        "", "Each row is one NCT record. Interventions include controls and diagnostic agents. Purpose and phase follow the registry. "
        "A result date links to the posted tables. A dash means no posted results or an unspecified field.",
    ]
    for status in (*ACTIVE, PLANNED, "review"):
        group = review if status == "review" else {k: r for k, r in als.items() if r["status"] == status}
        label = {"ACTIVE_NOT_RECRUITING": "Active, not recruiting", "review": "Additional matches for manual review"}.get(status, status.replace("_", " ").capitalize())
        lines.extend(["", f"## {label} ({len(group)})", ""])
        if not group:
            lines.append("None.")
            continue
        lines.extend(["| Study | Interventions | Phase / purpose | Updated | Results |",
                      "| --- | --- | --- | --- | --- |"])
        for key, r in sorted(group.items(), key=lambda item: (item[1]["updated"], item[0]), reverse=True):
            stale = stale_status(r["verified"], stamp)
            url = WEB + key
            result = f"[{r['posted'] or 'Posted'}]({url}?tab=results)" if r["results"] else "—"
            names = ", ".join(clean(x["name"]) for x in r["interventions"])
            phase = "/".join(r["phase"]).replace("PHASE", "").replace("EARLY_", "Early ") or "—"
            purpose = r["purpose"].replace("_", " ").lower() or "—"
            title = clean(r["title"])
            lines.append(f"| [{key}]({url}) {title} | {names} | {phase} / {purpose} | {r['updated']}{' †' if stale else ''} | {result} |")
    return "\n".join(lines) + "\n"


def compare(previous, current):
    if current["dataTimestamp"] < previous["dataTimestamp"] or previous["query"] != current["query"]:
        raise ValueError("Older registry release or changed query. Check baseline manually.")
    old, new = previous["records"], current["records"]
    if len(new) < 0.9 * len(old):
        raise ValueError("Large drop in registry coverage. Check manually.")
    for key in sorted(old.keys() - new.keys()):
        yield f"LEFT SEARCH (check record) {WEB}{key}"
    for key, row in sorted(new.items()):
        before = old.get(key)
        changes = []
        if not before:
            changes.append("NEW MATCH first posted " + row["first"])
        else:
            if before["status"] != row["status"]:
                changes.append(before["status"] + " -> " + row["status"])
            if before["scope"] != row["scope"]:
                changes.append("scope -> " + row["scope"])
            if before["results"] and not row["results"]:
                changes.append("results flag removed")
            if row["results"] and before["results"] and row != before:
                changes.append("record with existing results updated, check tables")
        if row["results"] and (not before or not before["results"]):
            changes.append(("RESULTS ON ENTRY " if not before else "NEW RESULTS ") + row["posted"])
        if row != before:
            yield f"{'; '.join(changes) or 'record updated'} | {row['scope']} | {row['status']} | {WEB}{key} | {row['title']}"


def write(path, text):
    with NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as f:
        f.write(text)
    Path(f.name).replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--refresh", action="store_true", help="regenerate both tracked files")
    action.add_argument("--state", type=Path, help="compare and advance a private local snapshot")
    args = parser.parse_args()
    if args.state and (args.state.resolve() == BASE or args.state.suffix != ".json"):
        parser.error("Choose a separate JSON state file")
    current = scan()
    state = args.state or BASE
    source = state if state.exists() else BASE
    if source.exists():
        previous = json.loads(source.read_text(encoding="utf-8"))
        changes = list(compare(previous, current))
        print(f"{len(changes)} changes since {previous['dataTimestamp']}")
        for line in changes:
            print(line)
    elif not args.refresh:
        parser.error("Missing baseline")
    markdown = render(current)
    print(markdown.splitlines()[4])
    if args.refresh or args.state:
        write(state, json.dumps(current, indent=2, ensure_ascii=False, sort_keys=True) + "\n")
    if args.refresh:
        write(ROOT / "active-als-trials.md", markdown)


if __name__ == "__main__":
    main()
