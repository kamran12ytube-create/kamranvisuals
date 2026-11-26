#!/usr/bin/env python3
"""Adds the guides from _src/guides.py to the top of the /insights article list,
in the visible HTML and in every React payload copy. Safe to run again:
guides already listed are skipped.

    python3 _src/patch_insights_list.py
"""
import datetime
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES  # noqa: E402
from react_patch import edit_page, element_at, page_files, read  # noqa: E402

ANCHOR = "how-much-does-3d-rendering-cost"
ANCHOR_TITLE = "How Much Does 3D Rendering Cost? Real 2026 Prices Compared"
ANCHOR_DESC = "Typical 2026 prices for 3D floor plans, interior and exterior renders and walkthrough videos — why quotes vary so much, and how to get a fair price."
ANCHOR_DATE = ('"dateTime":"2026-10-27","children":"October 27, 2026"', '<time dateTime="2026-10-27">October 27, 2026</time>')


def nice(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.strftime('%B')} {dt.day}, {dt.year}"


def js(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


html_file, _ = page_files("insights")
already = {g["slug"] for g in GUIDES if f'href="/insights/{g["slug"]}"' in read(html_file)}
todo = [g for g in GUIDES if g["slug"] not in already]
if not todo:
    print("All guides already listed.")
    sys.exit(0)


def payload_fn(text):
    start = text.find(f'["$","li","{ANCHOR}",{{"className":"group relative grid gap-4 py-10')
    if start < 0:
        return text
    card = text[start: element_at(text, start)]
    clones = []
    for g in todo:
        c = card.replace(f'"li","{ANCHOR}"', f'"li","{g["slug"]}"')
        # Plain <a>, not the Next.js router link: these pages have no React data to prefetch.
        c = re.sub(r'\["\$","\$L[0-9a-z]+",null,\{"href":"/insights/' + ANCHOR + '"',
                   lambda _m: f'["$","a",null,{{"href":"/insights/{g["slug"]}"', c, count=1)
        c = c.replace(f'"children":"{js(ANCHOR_TITLE)}"', f'"children":"{js(g["title"])}"')
        c = c.replace(f'"children":"{js(ANCHOR_DESC)}"', f'"children":"{js(g["description"])}"')
        c = c.replace(ANCHOR_DATE[0], f'"dateTime":"{g["date"]}","children":"{nice(g["date"])}"')
        c, n = re.subn(r',\d+," min read"\]', f',{g["minutes"]}," min read"]', c, count=1)
        assert n == 1, "min read not found"
        assert g["slug"] in c and js(g["title"]) in c and ANCHOR not in c, g["slug"]
        clones.append(c)
    return text[:start] + ",".join(clones) + "," + text[start:]


def dom_fn(s):
    m = re.search(r'<li class="group relative grid gap-4 py-10[^"]*">(?:(?!</li>).)*?/insights/' + ANCHOR + r'".*?</li>', s, re.S)
    card = m.group(0)
    clones = []
    for g in todo:
        c = card.replace(f'href="/insights/{ANCHOR}"', f'href="/insights/{g["slug"]}"')
        c = c.replace(f">{html.escape(ANCHOR_TITLE, quote=False)}<", f">{html.escape(g['title'], quote=False)}<")
        c = c.replace(f">{html.escape(ANCHOR_DESC, quote=False)}<", f">{html.escape(g['description'], quote=False)}<")
        c = c.replace(ANCHOR_DATE[1], f'<time dateTime="{g["date"]}">{nice(g["date"])}</time>')
        c = re.sub(r"</span>\d+<!-- --> min read", f"</span>{g['minutes']}<!-- --> min read", c, count=1)
        assert ANCHOR not in c, g["slug"]
        clones.append(c)
    return s[: m.start()] + "".join(clones) + s[m.start():]


n = edit_page("insights", dom_fn=dom_fn, payload_fn=payload_fn)
print(f"Listed {len(todo)} guides; updated {n} payload copies.")
