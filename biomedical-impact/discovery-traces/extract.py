"""Extract public administrative fields only from saved ClinicalTrials.gov API v2 JSON."""
import csv
import hashlib
import json
from pathlib import Path
import sys

STUDIES = {
    "NCT05923905": "FB",
    "NCT06215755": "VRG",
    "NCT05279755": "PRO",
    "NCT06008249": "MAG",
    "NCT05903690": "RAG",
    "NCT06556394": "RAG",
    "NCT07077668": "RAG",
    "NCT06645197": "SNUG",
    "NCT07169175": "SNUG",
}


def extract(folder):
    for nct, project in STUDIES.items():
        body = (folder / (nct + ".json")).read_bytes()
        data = json.loads(body)
        p = data["protocolSection"]
        if p["identificationModule"]["nctId"] != nct:
            raise ValueError(nct)
        s = p["statusModule"]
        start = s["startDateStruct"]
        count = p["designModule"]["enrollmentInfo"]
        yield dict(project=project, nct=nct,
                   sponsor=p["sponsorCollaboratorsModule"]["leadSponsor"]["name"],
                   locations="|".join(sorted({a["country"] for a in
                       p.get("contactsLocationsModule", {}).get("locations", []) if a.get("country")})),
                   start=start["date"], start_type=start["type"],
                   first_post=s["studyFirstPostDateStruct"]["date"],
                   updated=s["lastUpdatePostDateStruct"]["date"], status=s["overallStatus"],
                   count=count["count"], count_type=count["type"],
                   results=int(data["hasResults"]),
                   url="https://clinicaltrials.gov/api/v2/studies/" + nct,
                   sha256=hashlib.sha256(body).hexdigest())


if __name__ == "__main__":
    rows = list(extract(Path(sys.argv[1])))
    out = csv.DictWriter(sys.stdout, rows[0].keys(), lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
