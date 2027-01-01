"""Recheck the cited legislative texts and grant entries using local public files."""
import csv
import hashlib
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            digest.update(block)
    require(digest.hexdigest() == expected, f"Source changed: {path}")


def bill_text(path):
    if path.suffix == ".pdf":
        text = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], text=True)
        # Retain numbered legislative lines and remove their printed line numbers.
        text = "\n".join(m[1] for line in text.splitlines()
                         if (m := re.match(r"^\s*\d{1,2}\s+(.+\S.*)$", line)))
    else:
        text = re.sub(r"<(script|style).*?</\1>", "", path.read_text(encoding="utf-8"), flags=re.S)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub("[^a-z0-9]", "", text.lower())


def legislation(folder):
    texts = {}
    for row in read("bills.csv"):
        path = folder / row["file"]
        verify(path, row["sha256"])
        texts[path.stem] = bill_text(path)
    require("serverracks" in texts["s6394a"], "S6394A")
    require("commonownershipatthesamesite" in texts["s8540"] and
            "peakdemandoftwentymegawattsormore" in texts["s8540"], "S8540")
    connected = "contiguousadjacentorotherwiseconnectedsites"
    require(all(connected not in texts[k] for k in ("s6394a", "s8540")), "Earlier bills")
    defs = []
    for key in ("nytext", "nyassembly", "amended", "nyasam"):
        text = texts[key]
        start = text.index("datacentershallmean")
        defs.append(text[start:text.index("2control", start)])
    require(len(set(defs)) == 1 and connected in defs[0] and
            "commoncontrol" in defs[0] and "twentymegawatts" in defs[0], "NY definitions")
    for key in ("ny10642", "ny11560"):
        require("commonownershiporcontrolatthesamesite" in texts[key] and
                "serverracks" not in texts[key], key)
    sections = []
    for key in ("sandtext", "final", "federal", "house44"):
        text = texts[key]
        sections.append(text[text.index("moratoriumonconstructionofnewartificial"):])
    require(len(set(sections)) == 1 and len(sections[0]) == 4921, "Federal sections 3–4")
    for phrase in (connected, "commoncontrol", "20kilowatts", "coolingsystems", "sec4exportcontrols"):
        require(phrase in sections[0], phrase)
    print(f"Checked {len(texts)} texts. Four NY definitions agree. Four federal extracts agree.")


TAGS = {"RecipientTable": "Schedule I cash",
        "GrantOrContributionPdDurYrGrp": "990-PF paid",
        "GrantOrContriApprvForFutGrp": "990-PF future approval"}


def grant_items(path):
    # Stream large returns. Store only the matching public grant fields.
    for _, node in ET.iterparse(path, events=("end",)):
        tag = node.tag.split("}")[-1]
        if tag not in TAGS:
            continue
        name = node.findtext(".//{*}BusinessNameLine1Txt", "")
        ein = node.findtext("{*}RecipientEIN", "")
        if ein == "811839685" or name.upper() in {"TECHCONGRESS", "TECHCONGRESS FOUNDATION"}:
            require(ein in ("", "811839685"), name)
            purpose = node.findtext("{*}PurposeOfGrantTxt") or node.findtext("{*}GrantOrContributionPurposeTxt")
            amount = node.findtext("{*}CashGrantAmt") or node.findtext("{*}Amt")
            yield TAGS[tag], amount, purpose
        node.clear()


def grants(folder):
    rows = read("grants.csv")
    objects = {r["object_id"] for r in rows}
    for obj in sorted(objects):
        group = [r for r in rows if r["object_id"] == obj]
        path = folder / (obj + "_public.xml")
        verify(path, group[0]["xml_sha256"])
        header = next(node for _, node in ET.iterparse(path) if node.tag.endswith("}ReturnHeader"))
        for row in group:
            require(header.findtext("{*}Filer/{*}EIN") == row["filer_ein"], obj)
            require(header.findtext("{*}TaxPeriodEndDt") == row["period_end"], obj)
        expected = [(r["record"], r["usd"], r["purpose"]) for r in group]
        require(sorted(grant_items(path)) == sorted(expected), obj)
    require(len(objects) == 9 and len(rows) == 13, "Selected return coverage")
    print(f"Checked {len(rows)} entries in {len(objects)} donor filings, including future approvals.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 audit.py DIRECTORY_WITH_SOURCE_FILES")
    legislation(Path(sys.argv[1]))
    grants(Path(sys.argv[1]))
