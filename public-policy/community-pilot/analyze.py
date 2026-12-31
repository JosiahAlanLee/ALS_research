"""Run with Python 3.11+ from any directory. No network or packages needed."""
import csv
from collections import Counter
from math import factorial
from pathlib import Path
from statistics import correlation, median

root = Path(__file__).resolve().parent


def read(name):
    with (root / name).open() as f:
        return list(csv.DictReader(f))


def ranks(values):
    ordered = sorted(values)
    return [ordered.index(x) + (ordered.count(x) + 1) / 2 for x in values]


def rho(rows, field):
    return correlation(ranks([r[field] for r in rows]), ranks([r["support"] for r in rows]))


def permutation(rows, field):
    # Exact two-sided randomization reference, with ties. Center and double
    # ranks for integer dot products. Each assignment gets one count.
    n = len(rows)
    x = [int(2*v-n-1) for v in ranks([r[field] for r in rows])]
    y = [int(2*v-n-1) for v in ranks([r["support"] for r in rows])]
    observed = abs(sum(a*b for a,b in zip(x,y)))
    counts = [Counter() for _ in range(1 << n)]
    counts[0][0] = 1
    for mask in range((1 << n)-1):
        a = x[mask.bit_count()]
        for j,b in enumerate(y):
            if not mask & (1 << j):
                next_counts = counts[mask | (1 << j)]
                for score, ways in counts[mask].items():
                    next_counts[score + a*b] += ways
    assert sum(counts[-1].values()) == factorial(n)
    return sum(w for k,w in counts[-1].items() if abs(k) >= observed)/factorial(n)


def summarize(rows, field):
    selected = [r for r in rows if r.get(field) is not None]
    estimates = [rho(selected[:i]+selected[i+1:], field) for i in range(len(selected))]
    reference = f"{permutation(selected,field):.3f}" if field in ("fiber","down","latency","alternate","nuclear") else "—"
    return f"{len(selected)} | {rho(selected, field):+.2f} | {min(estimates):+.2f} to {max(estimates):+.2f} | {reference}"


def main():
    records = read("votes.csv")
    monthly = read("monthly.csv")
    assert len(records) == len({(r["state"], r["place"]) for r in records}) == 19
    assert len(monthly) == len({(r["state"], r["place"], r["month"]) for r in monthly})
    for r in records:
        r["support"] = 100 * int(r["yes"]) / (int(r["yes"]) + int(r["no"]))
        if r["nuclear_no"]:
            r["nuclear"] = 100 * int(r["nuclear_no"]) / (int(r["nuclear_yes"]) + int(r["nuclear_no"]))
        if r["listing_month"] < "2026-11":
            r["fiber"] = float(r["fiber_pct"])
        if r["alternate_fiber_pct"]:
            r["alternate"] = float(r["alternate_fiber_pct"])
        m = [x for x in monthly if (x["place"], x["state"]) == (r["place"], r["state"])]
        r["tests"] = sum(int(x["tests"]) for x in m)
        for prefix, sample in [("", m), ("early_", [x for x in m if x["month"] < "202601"]),
                               ("late_", [x for x in m if x["month"] > "202601"])]:
            if sample:
                r[prefix+"down"] = median(float(x["down_mbps"]) for x in sample)
                r[prefix+"latency"] = median(float(x["latency_ms"]) for x in sample)
        if len(m) == 6 and min(int(x["tests"]) for x in m) >= 30:
            r["dense_down"] = r["down"]
            r["dense_latency"] = r["latency"]
    print("# Local comparisons\n")
    print("Each row represents a place. Network values are medians of available monthly medians. "
          "Fiber is the largest reported single-provider footprint in the pre-vote BroadbandNow listings. "
          "See [methods and sources](methods.md) for the time windows and missing values.\n")
    print("| Place | Restriction yes % | Fiber % | Tests | Mbps | ms | 1987 nuclear no % |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in records:
        metrics = [f"{r[k]:.1f}" if k in r else "—" for k in ("support","fiber","tests","down","latency","nuclear")]
        metrics[2] = str(r["tests"]) if r["tests"] else "—"
        print(f"| {r['place']}, {r['state']} | " + " | ".join(metrics) + " |")
    print("\n## Spearman rank correlations with restriction vote share\n")
    print("Positive means higher values accompany more yes votes. Ranges omit each place once. "
          "They are sensitivity checks, not confidence intervals.\n")
    print("| Group | Measure | Places | Rank correlation | Leave one out | Permutation p |")
    print("| --- | --- | ---: | ---: | --- | ---: |")
    oh = [r for r in records if r["state"] == "OH"]
    me = [r for r in records if r["state"] == "ME"]
    pause = [r for r in me if r["place"] != "North Berwick"]
    fields = ["fiber","down","latency","early_down","late_down","early_latency","late_latency",
              "dense_down","dense_latency"]
    for group, sample, keys in [("OH bans", oh, fields+["alternate"]),
                                ("OH same places", [r for r in oh if "fiber" in r], ["alternate"]),
                                ("OH verified 25 MW subset", [r for r in oh if r["measure"]=="over 25 MW"], ["down","latency","alternate"]),
                                ("ME pauses", pause, fields+["nuclear"]),
                                ("ME with North Berwick", me, ["fiber","down","latency","nuclear"])]:
        for key in keys:
            print(f"| {group} | {key.replace('_',' ')} | {summarize(sample, key)} |")


if __name__ == "__main__":
    main()
