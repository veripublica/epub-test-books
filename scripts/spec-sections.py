# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Look up the section number and title of every clause the set READMEs link.

    python3 scripts/spec-sections.py              write scripts/lib/spec-sections.json
    python3 scripts/spec-sections.py --cache DIR  keep the downloaded pages

The file maps each linked URL to the specification's own section number and
title. `release.py index` reads it for the `clause` fields, so the index can
be written without the network. Run this after a set links a new section, and
before a release: the living standards renumber their sections.

An anchor that is not a heading (a definition, an attribute) gets the section
it stands in. A link with no anchor (OCF 2.0.1 is a Word file, the ZIP
application note is plain text) takes what the README's own link text says.
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
import tempfile
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release  # noqa: E402

spec = importlib.util.spec_from_file_location("spec_quotes", ROOT / "scripts/spec-quotes.py")
quotes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quotes)

HEADING = re.compile(r"<h([1-6])\b[^>]*>(.*?)</h\1>", re.S | re.I)
NUMBER = re.compile(r"^(?:Appendix\s+)?((?:\d+|[A-Z])(?:\.\d+)*)(?:[.:]|\s|$)[\s:.]*(.*)$", re.S)


def text_of(fragment: str) -> str:
    fragment = re.sub(r"<del\b.*?</del>", "", fragment, flags=re.S | re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", fragment)).replace("⁠", "")
    return re.sub(r"\s+", " ", text).strip(" ›§¶# ")


def split(heading: str) -> dict:
    heading = re.sub(r"^Success Criterion (?=\d)", "", heading)          # WCAG
    m = NUMBER.match(heading)
    if m and (m.group(1)[0].isdigit() or "." in m.group(1) or heading.startswith("Appendix")
              or re.match(r"[A-Z][.:] ", heading)):
        return {"section": m.group(1), "title": m.group(2).strip() or None}
    return {"section": None, "title": heading}


def find(page: str, anchor: str) -> dict | None:
    a = re.escape(anchor)
    # An id first: a name can also belong to a <meta> (name="viewport").
    m = (re.search(rf'\bid=["\']?{a}(?=["\'\s>])', page)
         or re.search(rf'<a\b[^>]*\bname=["\']?{a}(?=["\'\s>])', page))
    if not m:
        return None
    start = page.rfind("<", 0, m.end())
    above: list[tuple[int, dict]] = []          # the headings before the anchor
    here = None
    for h in HEADING.finditer(page):
        level, got = int(h.group(1)), split(text_of(h.group(2)))
        if h.end() <= start:
            above.append((level, got))
            continue
        # The anchor is in this heading, or nothing but markup stands between them.
        if h.start() <= start or not text_of(page[start:h.start()]):
            here = (level, got)
        break
    here = here or (above.pop() if above else None)
    if here is None:
        return None
    level, got = here
    # A heading with no number of its own stands in the numbered one above it.
    for lv, up in reversed(above):
        if got["section"]:
            break
        if lv < level:
            level, got = lv, up
    return got if got["section"] else here[1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", type=Path, help="keep downloaded pages here")
    args = ap.parse_args()
    cache = args.cache or Path(tempfile.mkdtemp(prefix="spec-sections-"))
    cache.mkdir(parents=True, exist_ok=True)
    out, bad = {}, []
    for url in sorted({u for r in release.BOOKS.rglob("README.md")
                       for _, u, *_ in release.clause_links(r.read_text(encoding="utf-8"))}):
        base, _, anchor = url.partition("#")
        if not anchor:
            continue
        page = quotes.fetch(base, cache)
        got = find(page, urllib.parse.unquote(anchor)) if page else None
        if not got:
            bad.append(url)
            continue
        out[url] = got
    release.SECTIONS.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{release.SECTIONS.relative_to(ROOT)}: {len(out)} links")
    for url in bad:
        print(f"no such anchor: {url}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
