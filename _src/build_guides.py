#!/usr/bin/env python3
"""Builds the plain-HTML guide pages in /insights from _src/guides.py.

    python3 _src/build_guides.py

The pages reuse the site's existing article design (header, footer, fonts,
stylesheet, Google Analytics) taken from TEMPLATE, but carry no React
hydration data, so their content lives in exactly one place. A small inline
script replaces the React mobile-menu toggle.
"""
import datetime
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_src"))
from guides import GUIDES  # noqa: E402

SITE = "https://kamranvisuals.com"
TEMPLATE = os.path.join(ROOT, "insights", "how-to-draw-house-plans.html")
AUTHOR_ID = f"{SITE}/#person"

# Existing React articles, listed under "More insights" on each guide.
EXISTING = [
    ("How Much Does 3D Rendering Cost? Real 2026 Prices Compared", "/insights/how-much-does-3d-rendering-cost"),
    ("How to Draw House Plans (And When to Get Them Drawn for You)", "/insights/how-to-draw-house-plans"),
    ("3D Floor Plans vs. Interior Renders: Which Do You Need?", "/insights/3d-floor-plans-vs-interior-renders"),
]

MENU_SCRIPT = """<script>(function(){var b=document.querySelector('button[aria-controls="mobile-menu"]'),m=document.getElementById('mobile-menu');if(!b||!m)return;function s(o){m.hidden=!o;b.setAttribute('aria-expanded',String(o));document.documentElement.style.overflow=o?'hidden':'';var l=b.querySelector('.sr-only');if(l)l.textContent=o?'Close menu':'Open menu';}b.addEventListener('click',function(){s(m.hidden);});m.addEventListener('click',function(e){if(e.target.closest('a'))s(false);});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden){s(false);b.focus();}});})();</script>"""


def esc(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c") + "</script>"


def sub1(pattern, repl, s, flags=re.S):
    out, n = re.subn(pattern, lambda m: repl, s, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"Template changed: pattern not found: {pattern[:80]}")
    return out


def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return f"{dt.strftime('%B')} {dt.day}, {dt.year}"


def build(g, tpl, arrow_svg):
    url = f"{SITE}/insights/{g['slug']}"
    img_file, img_w, img_h, img_alt, img_caption = g["image"]
    img_url = f"{SITE}/images/projects/{img_file}"
    title, desc = g["title"], g["description"]
    s = tpl

    # ---- <head> ----------------------------------------------------------------
    head, body = s.split("</head>", 1)
    gtag = re.search(r"<script>window\.dataLayer=.*?</script>", head, re.S).group(0)
    head = re.sub(r"<script\b[^>]*>.*?</script>", "", head, flags=re.S)
    head = re.sub(r'<link rel="preload" as="script"[^>]*/>', "", head)
    head = sub1(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head)
    for name in ("description", "twitter:title", "twitter:description", "twitter:image"):
        val = {"description": desc, "twitter:title": title, "twitter:description": desc, "twitter:image": img_url}[name]
        head = sub1(rf'<meta name="{re.escape(name)}" content="[^"]*"/>', f'<meta name="{name}" content="{esc(val)}"/>', head)
    for prop, val in (("og:title", title), ("og:description", desc), ("og:url", url), ("og:image", img_url),
                      ("og:image:width", str(img_w)), ("og:image:height", str(img_h)), ("og:image:alt", img_alt)):
        head = sub1(rf'<meta property="{re.escape(prop)}" content="[^"]*"/>', f'<meta property="{prop}" content="{esc(val)}"/>', head)
    head = sub1(r'<link rel="canonical" href="[^"]*"/>', f'<link rel="canonical" href="{url}"/>', head)
    head = head.replace('<meta name="theme-color"', gtag + '<meta name="theme-color"', 1)

    # ---- <body> ----------------------------------------------------------------
    body = re.sub(r"<script\b[^>]*>.*?</script>", "", body, flags=re.S)
    body = re.sub(r'(<span aria-current="page" class="text-ink">)[^<]*(</span>)', lambda m: m.group(1) + esc(title) + m.group(2), body, count=1)
    body = sub1(r'<p class="eyebrow">[^<]*</p><h1 class="display mt-4 text-h1">[^<]*</h1><p class="mt-6 max-w-3xl text-lg leading-relaxed text-ink-soft">[^<]*</p>',
                f'<p class="eyebrow">{esc(g["eyebrow"])}</p><h1 class="display mt-4 text-h1">{esc(title)}</h1>'
                f'<p class="mt-6 max-w-3xl text-lg leading-relaxed text-ink-soft">{esc(desc)}</p>', body)
    body = sub1(r'<time dateTime="[^"]*">[^<]*</time> ·<!-- --> <!-- -->\d+<!-- --> min read',
                f'<time dateTime="{g["date"]}">{nice_date(g["date"])}</time> · {g["minutes"]} min read', body)

    figure = (f'<figure><img src="/images/projects/{img_file}" alt="{esc(img_alt)}" width="{img_w}" height="{img_h}" '
              f'fetchpriority="high" decoding="async" style="width:100%;height:auto"/>'
              f'<figcaption class="mt-3 text-sm text-ink-muted">{esc(img_caption)}</figcaption></figure>')
    faq_html = '<h2>Frequently asked questions</h2>' + "".join(
        f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in g["faqs"])
    prose = figure + g["body"].strip() + faq_html
    body, n = re.subn(r'(<div class="prose-arch max-w-\[42rem\] lg:col-span-8">).*?(</div><aside)',
                      lambda m: m.group(1) + prose + m.group(2), body, count=1, flags=re.S)
    assert n == 1, "prose block not found"

    related = "".join(f'<li><a class="link-underline" href="{href}">{esc(name)}</a></li>' for name, href in g["related"])
    body, n = re.subn(r'(<h2 class="eyebrow">Related services</h2><ul class="mt-4 space-y-3">).*?(</ul>)',
                      lambda m: m.group(1) + related + m.group(2), body, count=1, flags=re.S)
    assert n == 1, "related services not found"

    others = [(o["title"], f"/insights/{o['slug']}") for o in GUIDES if o["slug"] != g["slug"]][:3] + EXISTING[:1]
    more = "".join(
        f'<li><a class="group flex h-full items-center justify-between gap-6 bg-paper p-6 hover:bg-white md:p-8" href="{href}">'
        f'<span class="display text-2xl leading-snug">{esc(t)}</span>{arrow_svg}</a></li>' for t, href in others)
    body, n = re.subn(r'(<h2 id="more-articles" class="eyebrow">More insights</h2><ul class="mt-6 grid gap-px bg-line md:grid-cols-2">).*?(</ul>)',
                      lambda m: m.group(1) + more + m.group(2), body, count=1, flags=re.S)
    assert n == 1, "more insights not found"

    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
         "image": img_url, "datePublished": g["date"], "dateModified": g["date"],
         "author": {"@id": AUTHOR_ID, "@type": "Person", "name": "Muhammad Kamran", "url": f"{SITE}/about"},
         "publisher": {"@type": "Organization", "name": "Kamran Architectural Visuals", "url": f"{SITE}/"},
         "mainEntityOfPage": url, "keywords": g["keyword"]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Insights", "item": f"{SITE}/insights"},
            {"@type": "ListItem", "position": 3, "name": title, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faqs"]]},
    ]
    body = body.replace('<main id="main" tabindex="-1" class="flex-1 outline-none">',
                        '<main id="main" tabindex="-1" class="flex-1 outline-none">' + "".join(ld(x) for x in schema), 1)
    body = body.replace("</body>", MENU_SCRIPT + "</body>", 1)
    return head + "</head>" + body


def main():
    tpl = open(TEMPLATE, encoding="utf-8").read()
    arrow = re.search(r'<li><a class="group flex h-full items-center justify-between gap-6 bg-paper p-6 hover:bg-white md:p-8" href="[^"]*"><span class="display text-2xl leading-snug">[^<]*</span>(<svg.*?</svg>)</a></li>',
                      tpl, re.S).group(1)
    for g in GUIDES:
        out = build(g, tpl, arrow)
        path = os.path.join(ROOT, "insights", g["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
        print("wrote", os.path.relpath(path, ROOT), f"({len(out) // 1024} KB)")


if __name__ == "__main__":
    main()
