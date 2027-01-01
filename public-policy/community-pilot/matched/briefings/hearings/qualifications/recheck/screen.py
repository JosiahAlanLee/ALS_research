"""Run in a separate directory with paths to classification.csv and downloaded indexes."""
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
import csv, gzip, html, re, sys, unicodedata

PREFIX_RE = re.compile(r'^(?:the honorable|dr|mrs|mr|ms|prof|rev)\.?\s+', re.I)
UPPER_CRED_RE = re.compile(
    r'(?:,?\s+|\s+)(?:'
    r'M\.?D\.?|Ph\.?D\.?|D\.?Phil\.?|C\.?F\.?A\.?|M\.?P\.?P\.?|'
    r'M\.?B\.?A\.?|M\.?P\.?A\.?|J\.?D\.?|LL\.?M\.?|FAANS|'
    r'M\.S\.?|M\.A\.?|R\.N\.?|II|III|IV'
    r')\s*$'
)
LOWER_SUFFIX_RE = re.compile(
    r'\s+(?:jr|sr|ii|iii|iv|m\.?d|ph\.?d|d\.?phil|c\.?f\.?a|m\.?p\.?p|'
    r'm\.?b\.?a|m\.?p\.?a|j\.?d|ll\.?m|esq|f\.?a\.?a\.?n\.?s)\.?\s*$'
)


def normalize(s):
    s = PREFIX_RE.sub('', s.strip())
    s = s.split(',')[0].strip()
    while UPPER_CRED_RE.search(s):
        s = UPPER_CRED_RE.sub('', s).strip()
    s = s.lower()
    while LOWER_SUFFIX_RE.search(s):
        s = LOWER_SUFFIX_RE.sub('', s).strip()
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    words = re.findall('[a-z]+', s)
    return (words[0], words[-1]) if len(words) > 1 else ()


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    roster, root = Path(args[0]), Path(args[1])
    names = defaultdict(list)
    hits = defaultdict(list)
    manifest = []

    for row in csv.DictReader(roster.open(encoding='utf-8', newline='')):
        key = normalize(row['name'])
        if key:
            names[key].append(int(row['listing']))

    def check(k, date, title, author, link):
        key = normalize(author)
        if key in names:
            hits[key].append((date, k, author, ' '.join(html.unescape(title).split()), link))

    for path in sorted(root.iterdir()):
        k = path.name
        if not re.fullmatch(r'n\d{4}|v\d+|a', k):
            continue
        data = path.read_bytes()
        count = 0
        if k == 'a':
            url = 'https://aclanthology.org/anthology.bib.gz'
            for rec in gzip.decompress(data).decode().split('\n@'):
                fields = dict(re.findall(r'^\s*(title|author|year|url) = "(.*?)",?\s*$', rec, re.M | re.S))
                year = fields.get('year', '')
                if not fields.get('author') or not year.isdigit() or int(year) > 2026:
                    continue
                count += 1
                for a in re.split(r'\s+and\s+', fields['author']):
                    check(k, year, fields.get('title', ''), ' '.join(reversed(a.split(', '))), fields.get('url', ''))
        elif k.startswith('n'):
            url = 'https://papers.nips.cc/paper_files/paper/' + k[1:]
            papers = re.findall(r'title="paper title" href="([^"]+)">([^<]+)</a>\s*<span class="paper-authors">([^<]+)</span>', data.decode())
            for link, title, authors in papers:
                count += 1
                for a in html.unescape(authors).split(','):
                    check(k, k[1:], title, a.strip(), 'https://papers.nips.cc' + link)
        else:
            url = 'https://proceedings.mlr.press/' + k + '/'
            for chunk in data.decode().split('<div class="paper">')[1:]:
                title = re.search('class="title">(.*?)</p>', chunk, re.S)
                authors = re.search('class="authors">(.*?)</span>', chunk, re.S)
                link = re.search('href="([^"]+)">abs<', chunk)
                if not all((title, authors, link)):
                    continue
                count += 1
                for a in html.unescape(authors[1]).split(','):
                    check(k, k, title[1], a.strip(), link[1])
        manifest.append((k, count, sha256(data).hexdigest(), url))
    with open('indexes.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['file', 'records_parsed', 'sha256', 'source'])
        w.writerows(manifest)
    with open('candidates.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['listings', 'date_or_volume', 'file', 'author', 'title', 'source'])
        for key in sorted(hits, key=lambda key: names[key][0]):
            for hit in sorted(hits[key]):
                w.writerow([','.join(map(str, names[key])), *hit])
    print(len(hits), 'name keys with candidates', sum(m[1] for m in manifest), 'records parsed')

    # Use grant identities only as leads. Amounts and purposes need the payout report.
    grants_path = Path(args[2])
    grants = list(csv.DictReader(grants_path.open(encoding='utf-8', newline='')))
    print("Grant records", len(grants), sha256(grants_path.read_bytes()).hexdigest())
    tokens = [(set(re.findall(r"[a-z]+", r["grantee"].lower())), r["id"]) for r in grants]
    with open("screen.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["listing", "name", "paper_matches", "grant_ids"])
        for row in csv.DictReader(roster.open(encoding="utf-8", newline="")):
            k = normalize(row["name"])
            assert k
            links = sorted(gid for words, gid in tokens if set(k) <= words)
            w.writerow([row["listing"], row["name"], len(hits[k]), "|".join(links)])


if __name__ == "__main__":
    main()
