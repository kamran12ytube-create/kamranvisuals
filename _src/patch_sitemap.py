#!/usr/bin/env python3
"""Adds the guides from _src/guides.py to sitemap.xml (with their image). Idempotent."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://kamranvisuals.com"
path = os.path.join(ROOT, "sitemap.xml")
s = open(path, encoding="utf-8").read()
added = 0
for g in GUIDES:
    loc = f"{SITE}/insights/{g['slug']}"
    if f"<loc>{loc}</loc>" in s:
        continue
    entry = (f"<url>\n<loc>{loc}</loc>\n<lastmod>{g['date']}</lastmod>\n<image:image>\n"
             f"<image:loc>{SITE}/images/projects/{g['image'][0]}</image:loc>\n</image:image>\n</url>\n")
    s = s.replace("</urlset>", entry + "</urlset>")
    added += 1
# The Insights index changes whenever a guide is added.
s = s.replace(f"<loc>{SITE}/insights</loc>\n</url>",
              f"<loc>{SITE}/insights</loc>\n<lastmod>{max(g['date'] for g in GUIDES)}</lastmod>\n</url>")
open(path, "w", encoding="utf-8").write(s)
print(f"sitemap: added {added} guides")
