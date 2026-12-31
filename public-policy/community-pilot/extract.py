"""Rebuild the aggregate network inputs from downloaded public files."""
import csv
import hashlib
import json
from pathlib import Path
import sys

import duckdb
import shapely
import shapely.geometry

root = Path(__file__).resolve().parent
src = Path(sys.argv[1])
places = {(r["state"], r["place"]) for r in csv.DictReader((root / "votes.csv").open())}


def verify(path, sha):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != sha:
            raise ValueError(path)


def save(name, rows):
    with (root / name).open("w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


monthly = [["state", "place", "month", "tests", "down_mbps", "latency_ms"]]
for r in csv.DictReader((root / "sources.csv").open()):
    path = src / r["filename"]
    verify(path, r["sha256"])
    if path.suffix != ".parquet":
        continue
    data = duckdb.read_parquet(str(path))
    cols = "subdivision1_iso_code, city, sample_count, download_p50, latency_p50"
    for state, town, n, speed, latency in sorted(data.filter(
            "country_code='US' AND subdivision1_iso_code IN ('OH','ME') AND city IS NOT NULL"
    ).project(cols).fetchall()):
        if (state, town) in places:
            monthly.append([state, town, r["month"], n, round(speed, 5), round(latency, 5)])
save("monthly.csv", monthly)

features = json.loads((src / "counties.json").read_text())["features"]
geo = {f["id"]: shapely.geometry.shape(f["geometry"]) for f in features if f["id"].startswith("06")}
assert len(geo) == 58
tiles = duckdb.read_parquet(str(src / "fixed2021.pq")).filter(
    "tile_x BETWEEN -125 AND -114 AND tile_y BETWEEN 32 AND 43"
).project("tile_x, tile_y, avg_d_kbps, avg_lat_ms, tests").fetchnumpy()
out = [["area", "tests", "tiles", "download_mbps", "latency_ms"]]
for area, polygon in [("06079", geo["06079"]), ("06037", geo["06037"]),
                      ("CA", shapely.union_all(list(geo.values())))]:
    shapely.prepare(polygon)
    inside = shapely.contains_xy(polygon, tiles["tile_x"], tiles["tile_y"])
    weights = tiles["tests"][inside].astype(float)
    def avg(field):
        return (weights * tiles[field][inside]).sum() / weights.sum()
    out.append([area, int(weights.sum()), len(weights), round(avg("avg_d_kbps") / 1000, 3),
                round(avg("avg_lat_ms"), 3)])
save("california-performance.csv", out)
