"""Verify pinned FEC periodic reports. Run without arguments for offline checks."""
import csv
import hashlib
import sys
import zipfile
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal as D
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAC = "C00930503"
CA = {"Wiener": "H8CA11116", "Chan": "H6CA11268", "Chakrabarti": "H6CA11219"}


def read(name):
    with (HERE / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def write(name, header, values):
    with (HERE / name).open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(sorted(values))


def rebuild(folder):
    with zipfile.ZipFile(folder / "cn26.zip") as z:
        candidates = {r[0]: r[2] for r in csv.reader(
            z.read(z.namelist()[0]).decode("latin1").splitlines(), delimiter="|")}
    candidates["H6TX33082"] = "DEM"  # Allred, TX-33. See README.
    reports, receipts, transfers = [], [], []
    ads = Counter()
    bores = []
    pinned = {r["filing"]: r["sha256"] for r in read("filings.csv")}
    for number, digest in pinned.items():
        path = folder / (number + ".fec")
        raw = path.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest, path
        rows = [line.rstrip("\r\n").split("\x1c") for line in raw.decode("latin1").split("\n")]
        head = rows[1]
        committee, start, end = head[1], head[13], head[14]
        if end > "20261123":
            continue
        assert head[0] in ("F3XN", "F3XA")
        assert not any(s in raw.lower() for s in (b"lighthaven", b"lightcone", b"rose garden"))
        spent = memo = D("0.00")
        for r in rows:
            if r[0].startswith("SA") and r[6].upper().startswith("PUBLIC FIRST"):
                source = r[6].upper().replace(",", "").replace(".", "").removesuffix(" INC")
                assert source in ("PUBLIC FIRST ACTION", "PUBLIC FIRST")
                if source == "PUBLIC FIRST":
                    assert r[25] == PAC
                    source = PAC
                kind = "in_kind" if r[22].lower().startswith("in-kind") else "cash"
                receipts.append((source, committee, r[19], kind, r[20], path.stem, r[2]))
            if committee == PAC and r[0] in ("SB22", "SB23") and r[24] in ("C00928374", "C00928390"):
                transfers.append((r[24], r[19], r[20], path.stem, r[2]))
            if r[0] != "SE":
                continue
            if r[42] == "X":
                memo += D(r[20])
                continue
            assert not r[42] and r[26] in ("S", "O")
            cid = r[27]
            if not cid:
                assert r[34:36] == ["11", "CA"]
                cid = CA[r[28].title()]
            ads[committee, cid, r[28].upper(), candidates[cid], r[26]] += D(r[20])
            if cid == "H6NY12214":
                bores.append((path.stem, r[2], r[19], r[21], r[20]))
            spent += D(r[20])
        url = f"https://docquery.fec.gov/dcdev/posted/{path.stem}.fec"
        reports.append((committee, start, end, path.stem, D(head[52] or "0.00"),
                        spent, memo, url, hashlib.sha256(raw).hexdigest()))
    write("bores.csv", "filing transaction se_field20 se_field22 usd", bores)
    write("filings.csv", "committee start end filing line24 schedule_e excluded_memo url sha256", reports)
    write("receipts.csv", "source recipient date kind usd filing transaction", receipts)
    write("transfers.csv", "recipient date usd filing transaction", transfers)
    write("targets.csv", "committee candidate surname party direction usd",
          [(*k, v) for k, v in ads.items()])


def check():
    reports = read("filings.csv")
    assert len(set(r["filing"] for r in reports)) == len(reports) == 26
    ends, gaps, totals, items = {}, {}, Counter(), Counter()
    for r in reports:
        c = r["committee"]
        start, end = [datetime.strptime(r[k], "%Y%m%d").date() for k in ("start", "end")]
        assert start <= end and (c not in ends or start == ends[c] + timedelta(days=1))
        ends[c] = end
        totals[c] += D(r["line24"])
        items[c] += D(r["schedule_e"])
        diff = D(r["schedule_e"]) - D(r["line24"])
        if diff:
            gaps[r["filing"]] = diff
    assert gaps == {"2047581": D("130")}
    assert len(ends) == 4 and all(str(end) == "2026-11-23" for end in ends.values())
    for r in read("../money.csv"):
        if r["category"] == "independent":
            assert totals[r["identifier"]] == D(r["usd"])
    received, sent, flows, ads = Counter(), Counter(), Counter(), Counter()
    for r in read("receipts.csv"):
        flows[r["source"], r["recipient"], r["kind"]] += D(r["usd"])
        if r["source"] == PAC and r["kind"] == "cash":
            received[r["recipient"], r["date"], D(r["usd"])] += 1
    for r in read("transfers.csv"):
        sent[r["recipient"], r["date"], D(r["usd"])] += 1
    assert received == sent and sent
    for r in read("targets.csv"):
        ads[r["committee"], r["party"], r["direction"]] += D(r["usd"])
        items[r["committee"]] -= D(r["usd"])
    assert not any(items.values())
    bores = read("bores.csv")
    total = sum(D(r["usd"]) for r in bores)
    assert total == sum(D(r["usd"]) for r in read("targets.csv") if r["candidate"] == "H6NY12214")
    for k in ("se_field20", "se_field22"):
        early = [r for r in bores if "20260128" < r[k] < "20260311"]
        assert all(r in early or r[k] > "20260327" for r in bores)
        assert len(early) == 5 and sum(D(r["usd"]) for r in early) == D("475095.25")
    print("Bores share of Jobs and Democracy", f"{total/totals['C00928374']:.1%}")
    assert sum(sent.values()) == 12 and sum(k[2]*n for k, n in sent.items()) == D("4590000")
    assert sum(v for (source, _, kind), v in flows.items()
               if source == "PUBLIC FIRST ACTION" and kind == "cash") == D("27750000")
    for table in (totals, flows, ads, gaps):
        for key, value in sorted(table.items()):
            print(key, f"{value:,.2f}")


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O to enable checks")
    if len(sys.argv) > 2:
        sys.exit("usage: python3 reconcile.py [raw-directory]")
    if len(sys.argv) == 2:
        rebuild(Path(sys.argv[1]))
    check()
