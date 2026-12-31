#!/usr/bin/env python3
"""Refresh _data/citations.json with citation counts from OpenAlex.

Counts are summed over the DOIs in _bibliography/papers.bib, not taken from an
author profile, so papers by other people with the same name are never included.

Usage: python3 bin/update_citations.py
"""
import datetime
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bib = (ROOT / "_bibliography/papers.bib").read_text(encoding="utf-8")
dois = sorted({d.lower() for d in re.findall(r"^\s*doi\s*=\s*\{(.+?)\}", bib, re.M)})

papers = []
for i in range(0, len(dois), 40):
    url = (
        "https://api.openalex.org/works?per-page=50"
        "&select=doi,title,cited_by_count,counts_by_year&filter=doi:" + "|".join(dois[i : i + 40])
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        papers += json.load(response)["results"]

by_year = {}
for paper in papers:
    for row in paper["counts_by_year"]:
        by_year[row["year"]] = by_year.get(row["year"], 0) + row["cited_by_count"]

counts = sorted((p["cited_by_count"] for p in papers), reverse=True)
data = {
    "updated": datetime.date.today().isoformat(),
    "total": sum(counts),
    "h_index": sum(1 for rank, c in enumerate(counts, 1) if c >= rank),
    "by_year": [{"year": y, "count": by_year[y]} for y in sorted(by_year)],
}
(ROOT / "_data/citations.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

print(f"{len(papers)} of {len(dois)} DOIs found")
print(json.dumps(data))
for p in sorted(papers, key=lambda p: -p["cited_by_count"])[:8]:
    print(p["cited_by_count"], p["title"][:80])
