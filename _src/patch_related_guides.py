#!/usr/bin/env python3
"""Adds a "Related guides" list under "Related services" on the service pages,
linking to the guides in _src/guides.py. Updates the visible HTML and every
React payload copy. Idempotent: pages that already have the list are skipped.

    python3 _src/patch_related_guides.py
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES  # noqa: E402
from react_patch import edit_page, element_at, page_files, read  # noqa: E402

BY_SLUG = {g["slug"]: g for g in GUIDES}
PAGES = {
    "3d-floor-plans": ["sketch-to-3d-floor-plan", "airbnb-3d-floor-plans", "adu-3d-rendering", "barndominium-3d-rendering"],
    "custom-house-plans": ["barndominium-3d-rendering", "adu-3d-rendering", "home-addition-3d-rendering", "sketch-to-3d-floor-plan"],
    "3d-rendering-services": ["kitchen-remodel-3d-rendering", "home-addition-3d-rendering", "barndominium-3d-rendering", "adu-3d-rendering"],
    "3d-walkthrough-video": ["barndominium-3d-rendering", "adu-3d-rendering"],
    "real-estate-3d-floor-plans": ["airbnb-3d-floor-plans", "sketch-to-3d-floor-plan"],
    "renderings-for-home-builders": ["home-addition-3d-rendering", "barndominium-3d-rendering", "kitchen-remodel-3d-rendering", "adu-3d-rendering"],
    "rendering-for-architects": ["kitchen-remodel-3d-rendering", "home-addition-3d-rendering"],
}
MARK = "related-guides-title"
UL_CLASS = "mt-6 grid gap-px bg-line md:grid-cols-3"


def payload_block(slugs):
    items = [["$", "li", s, {"children": ["$", "a", None, {"href": f"/insights/{s}", "className": "link-underline text-ink",
                                                           "children": BY_SLUG[s]["title"]}]}] for s in slugs]
    h2 = ["$", "h2", None, {"id": MARK, "className": "eyebrow mt-12", "children": "Related guides"}]
    ul = ["$", "ul", None, {"className": "mt-4 grid gap-x-8 gap-y-2 md:grid-cols-2", "children": items}]
    return json.dumps(h2, ensure_ascii=False, separators=(",", ":")) + "," + json.dumps(ul, ensure_ascii=False, separators=(",", ":"))


def dom_block(slugs):
    lis = "".join(f'<li><a class="link-underline text-ink" href="/insights/{s}">{html.escape(BY_SLUG[s]["title"], quote=False)}</a></li>' for s in slugs)
    return (f'<h2 id="{MARK}" class="eyebrow mt-12">Related guides</h2>'
            f'<ul class="mt-4 grid gap-x-8 gap-y-2 md:grid-cols-2">{lis}</ul>')


for page, slugs in PAGES.items():
    html_file, _ = page_files(page)
    if MARK in read(html_file):
        print(f"{page}: already has related guides")
        continue

    def payload_fn(text, slugs=slugs):
        k = text.find('"related-title"')
        if k < 0:
            return text
        st = text.find(f'["$","ul",null,{{"className":"{UL_CLASS}"', k)
        end = element_at(text, st)
        return text[:end] + "," + payload_block(slugs) + text[end:]

    def dom_fn(s, slugs=slugs):
        k = s.index('aria-labelledby="related-title"')
        st = s.index(f'<ul class="{UL_CLASS}">', k)
        end = s.index("</ul>", st) + len("</ul>")
        return s[:end] + dom_block(slugs) + s[end:]

    n = edit_page(page, dom_fn=dom_fn, payload_fn=payload_fn)
    print(f"{page}: added {len(slugs)} guides ({n} files)")
