"""Compute descriptive checks with one observation per place."""
import csv
from pathlib import Path
from statistics import correlation

root = Path(__file__).resolve().parent


def read(name):
    with (root / name).open() as f:
        return list(csv.DictReader(f))


def share(r, prefix=""):
    yes = int(r[prefix + "yes"])
    return yes / (yes + int(r[prefix + "no"]))


def rho(pairs):
    def ranks(xs):
        return [sum(v < x for v in xs) + xs.count(x)/2 for x in xs]
    return correlation(*(ranks(xs) for xs in zip(*pairs)))


places = read("places.csv")
votes = {(r["state"], r["place"]): r for r in read("../votes.csv")}
assert len(places) == len(votes) == 19
assert set(votes) == {(r["state"], r["place"]) for r in places}
for state in ("OH", "ME"):
    rows = [r for r in places if r["state"] == state]
    print(state, "complaints by category", [sum(int(r[k]) for r in rows) for k in list(rows[0])[2:8]])
    print("CAF matches", sum(any(list(r.values())[8:12]) for r in rows))
rows = [r for r in places if r["state"] == "ME"]
for prefix in ("q1_2021_", "q3_2023_"):
    for include_size in (False, True):
        pairs = [(share(r, prefix), share(votes["ME", r["place"]])) for r in rows
                 if include_size or r["place"] != "North Berwick"]
        loo = [rho(pairs[:i]+pairs[i+1:]) for i in range(len(pairs))]
        print(prefix, len(pairs), "rho %.3f omit-one range %.3f to %.3f" %
              (rho(pairs), min(loo), max(loo)))
electric = read("electricity.csv")
assert len(set((r["id"], r["year"]) for r in electric)) == len(electric) == 27
for uid in sorted(set(r["id"] for r in electric)):
    prices = [float(r["bundled_residential_cents_kwh"]) for r in electric if r["id"] == uid]
    print(uid, "change %.1f%%" % (100*(prices[-1]/prices[0]-1)))
