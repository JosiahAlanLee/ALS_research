"""Download public GovInfo Daily Digest committee summaries into a local cache."""
import concurrent.futures as cf
import gzip
from pathlib import Path
import re
import subprocess
import sys
import time

BASE = "https://www.govinfo.gov"
CACHE = Path("cache")
CACHE.mkdir(exist_ok=True)


def get(url, key, token):
    path = CACHE / (key + ".gz")
    if path.exists():
        return gzip.decompress(path.read_bytes()).decode()
    time.sleep(.25)
    data = subprocess.run(["curl", "--compressed", "-fsSL", "--max-time", "20", url],
                          capture_output=True)
    if data.returncode or token not in data.stdout.lower():
        print("unavailable", key, data.returncode, flush=True)
        return ""
    path.write_bytes(gzip.compress(data.stdout, mtime=0))
    return data.stdout.decode("utf8", "replace")


def collect(issue):
    index = get(f"{BASE}/metadata/pkg/{issue}/mods.xml", issue, b"<mods")
    for link in set(re.findall(r'https://www.govinfo.gov/content/pkg/[^"<>]+/html/[^"<>]*-PgD[^"<>]*\.htm', index)):
        block = index[max(0, index.index(link)-850):index.index(link)]
        if re.search("Committee Meetings|Committee Hearings", block, re.I):
            get(link, link.split("/")[-1], b"<pre>")


def main():
    for year in sys.argv[1:]:
        index = get(f"{BASE}/sitemap/CREC_{year}_sitemap.xml", "map"+year, b"<urlset")
        ids = sorted(set(re.findall(r'/app/details/(CREC-[^<]+)</loc>', index)))
        print(year, len(ids), flush=True)
        with cf.ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(collect, ids))
        print("done", year, len(list(CACHE.glob(f"CREC-{year}*.htm.gz"))), flush=True)


if __name__ == "__main__":
    main()
