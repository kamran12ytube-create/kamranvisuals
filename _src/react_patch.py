"""Helpers for editing the pre-rendered React (Next.js) pages safely.

Each React page keeps its content twice: the visible HTML, and the React data
("flight payload") used when the page starts up and for in-site navigation.
The payload lives inline in <page>.html (self.__next_f.push([1,"..."])),
in <page>.txt and in <page>/__next.*.txt. Edits must change every copy the
same way, or React shows the old version after the page loads.
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUSH_RE = re.compile(r"<script>self\.__next_f\.push\((\[1,.*?\])\)</script>", re.S)


def page_files(page):
    """page: path without extension relative to ROOT, e.g. 'insights' or 'insights/adu'."""
    html = os.path.join(ROOT, page + ".html")
    txts = [p for p in [os.path.join(ROOT, page + ".txt")] if os.path.exists(p)]
    txts += sorted(glob.glob(os.path.join(ROOT, page, "__next.*.txt")))
    return html, txts


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def html_payload(html_text):
    pushes = list(PUSH_RE.finditer(html_text))
    return pushes, "".join(json.loads(m.group(1))[1] for m in pushes)


def set_html_payload(html_text, new_payload):
    pushes, _ = html_payload(html_text)
    enc = json.dumps([1, new_payload], ensure_ascii=False).replace("<", "\\u003c")
    first = pushes[0]
    out = html_text[: first.start()] + f"<script>self.__next_f.push({enc})</script>"
    pos = first.end()
    for m in pushes[1:]:
        out += html_text[pos: m.start()]
        pos = m.end()
    return out + html_text[pos:]


def edit_page(page, dom_fn=None, payload_fn=None):
    """Apply dom_fn to the visible HTML and payload_fn to every payload copy.
    Returns the number of payload copies changed."""
    html, txts = page_files(page)
    s = read(html)
    pending = {}
    if payload_fn:
        _, payload = html_payload(s)
        new = payload_fn(payload)
        if new != payload:
            s = set_html_payload(s, new)
            pending[html] = s
        for t in txts:
            old = read(t)
            new = payload_fn(old)
            if new != old:
                pending[t] = new
    if dom_fn:
        s = dom_fn(s)
        pending[html] = s
    # Write only after every copy was transformed without error.
    for p, content in pending.items():
        write(p, content)
    return len(pending)


def element_at(text, start):
    """Return the end index of the JSON array that starts at text[start] == '['."""
    assert text[start] == "["
    depth, i, in_str = 0, start, False
    while i < len(text):
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "[" or c == "{":
            depth += 1
        elif c == "]" or c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    raise ValueError("unbalanced element")
