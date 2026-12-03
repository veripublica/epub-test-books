# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""Check that every quote in the set READMEs still stands in its specification.

    python3 scripts/spec-quotes.py                      every README, every spec
    python3 scripts/spec-quotes.py --only https://www.w3.org/TR/epub-34/
    python3 scripts/spec-quotes.py --cache DIR          keep the downloaded pages

A README's Clause section names a section and quotes it:

    EPUB 3.4, [`sec-roll`](https://www.w3.org/TR/epub-34/#sec-roll) (6.3.2 Roll; …):

    > When a roll layout is declared, each spine item MUST reference …

The script downloads each page once, turns it into plain text, and looks for
every quote. A quote with "[…]" is checked piece by piece, and a quoted table
row cell by cell. Each quote is reported as

    ok          found in the named section
    spacing     found there once white space is ignored (the quote's spacing differs)
    elsewhere   found on the page, but not in the named section
    missing     not found on the page
    unchecked   the page is not HTML (OCF 2.0.1 is a Word file)

and the script exits 1 if any quote is missing. It needs the network, so it
is not part of `release.py lint`. Run it when a specification is republished,
for example when EPUB 3.4 becomes a Recommendation.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import re
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[([^\]]*)\]\((https?://[^)#\s]+)(?:#([^)\s]+))?\)")
BLOCK = re.compile(r"</?(?:p|div|li|ul|ol|dl|dt|dd|td|th|tr|table|thead|tbody|br|h[1-6]|pre|section|blockquote|figure|figcaption|caption)\b[^>]*>", re.I)
FOLD = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', " ": " "})


SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def plain(fragment: str) -> str:
    fragment = re.sub(r"<del\b.*?</del>", "", fragment, flags=re.S | re.I)   # OPS 2.0.1 keeps change marks
    fragment = re.sub(r"<sub>(\d+)</sub>", lambda m: m.group(1).translate(SUB), fragment)
    fragment = re.sub(r"<sup>(\d+)</sup>", lambda m: m.group(1).translate(SUP), fragment)
    text = BLOCK.sub(" ", fragment)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", html.unescape(text).translate(FOLD)).strip()


def norm(quote: str) -> str:
    quote = re.sub(r"^[-*] ", "", quote.strip())          # a quoted list item
    return re.sub(r"\s+", " ", quote.replace("`", "").translate(FOLD)).strip()


def fetch(url: str, cache: Path) -> str | None:
    """The page as text, or None when it is not HTML (OCF 2.0.1 is a Word file)."""
    path = cache / (hashlib.sha256(url.encode()).hexdigest()[:16] + ".html")
    if not path.exists():
        request = urllib.request.Request(url, headers={"User-Agent": "spec-quotes (epub-test-books)"})
        with urllib.request.urlopen(request, timeout=60) as response:
            path.write_bytes(response.read())
    data = path.read_bytes()
    if b"<html" not in data[:4096].lower() and b"<!doctype html" not in data[:4096].lower():
        return None
    return data.decode("utf-8", errors="replace")


def diverge(text: str, piece: str) -> str:
    """Where the longest start of `piece` found in `text` stops, to show the difference."""
    lo, hi = 0, len(piece)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if piece[:mid] in text:
            lo = mid
        else:
            hi = mid - 1
    if lo == 0:
        return "    (no part of it found)"
    at = text.find(piece[:lo])
    return f"    quote: …{piece[max(0, lo - 40):lo + 40]}…\n    page:  …{text[max(0, at + lo - 40):at + lo + 40]}…"


def section_text(page: str, anchor: str) -> str | None:
    # WHATWG pages are minified and leave attribute values unquoted (id=foo).
    m = re.search(rf'\b(?:id|name)=["\']?{re.escape(anchor)}(?=["\'\s>])', page) if anchor else None
    if not m:
        return None
    start = page.rfind("<", 0, m.start())
    if page.startswith("<section", start):
        # the whole section, with the sections nested in it
        depth, i = 0, start
        for tag in re.finditer(r"<(/?)section\b", page[start:]):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                return plain(page[start:start + tag.end()])
        return plain(page[start:])
    end = page.find("<section", m.end())
    return plain(page[start:end if end != -1 else len(page)])


def squash(text: str) -> str:
    return re.sub(r"\s+", "", text)


def pieces(quote: str) -> list[str]:
    """What must be found for one quote: its parts around "[…]", or a table row's cells."""
    q = norm(quote)
    if q.startswith("|") and q.endswith("|"):
        out = []
        for cell in q.strip("|").split("|"):
            out += [c.strip() for c in cell.split(", ") if c.strip()]
        return out
    return [p.strip(" ,;") for p in q.split("[…]") if p.strip(" ,;")]


def clauses(readme: Path):
    """(url, anchor, quote) for every quote in the README's Clause section."""
    text = readme.read_text(encoding="utf-8")
    m = re.search(r"^## Clause\n(.*?)(?=^## )", text, re.M | re.S)
    if not m:
        return
    url = anchor = None
    for line in m.group(1).splitlines():
        if line.startswith("> "):
            if url:
                yield url, anchor, line[2:]
        elif line.strip():
            # A line that is not a quote names the source of the quotes after
            # it: its last link to a named section ("[`anchor`](url#anchor)"),
            # since "… [`a`](…) gives …, and its [`b`](…) says:" quotes b; a
            # plain link such as "(after [w3c/epub-specs#3114](…))" is not the
            # source. Failing both, nothing, and the quotes after it are skipped.
            links = LINK.findall(line)
            named = [l for l in links if l[0].startswith("`")] or links
            # "the-time-state-(type=time)" is written with %28 and %29 in a link.
            url, anchor = (named[-1][1], urllib.parse.unquote(named[-1][2]) or None) if named else (None, None)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--only", help="check only quotes whose page URL starts with this")
    ap.add_argument("--cache", type=Path, help="keep downloaded pages here")
    ap.add_argument("--books", type=Path, default=ROOT / "books")
    args = ap.parse_args()
    cache = args.cache or Path(tempfile.mkdtemp(prefix="spec-quotes-"))
    cache.mkdir(parents=True, exist_ok=True)
    pages: dict[str, str] = {}
    counts = {"ok": 0, "spacing": 0, "elsewhere": 0, "missing": 0, "unchecked": 0}
    for readme in sorted(args.books.rglob("README.md")):
        for url, anchor, quote in clauses(readme):
            if args.only and not url.startswith(args.only):
                continue
            if url not in pages:
                try:
                    pages[url] = fetch(url, cache)
                except OSError as exc:
                    print(f"cannot fetch {url}: {exc}", file=sys.stderr)
                    return 2
            if pages[url] is None:
                counts["unchecked"] += 1
                continue
            page_text = plain(pages[url])
            sec = section_text(pages[url], anchor)
            need = pieces(quote)
            items = [i.strip(" .") for i in norm(quote).split(",")] if "." not in norm(quote).rstrip(".") else []
            if sec is not None and all(p in sec for p in need):
                state = "ok"
            elif sec is not None and len(items) > 2 and all(i in sec for i in items):
                state = "ok"                                # a list, quoted as "a, b, c"
            elif all(p in page_text for p in need):
                state = "ok" if anchor is None else "elsewhere"     # no anchor: the page is the section
            elif all(squash(p) in squash(sec if sec is not None else page_text) for p in need):
                state = "spacing"
            else:
                state = "missing"
            counts[state] += 1
            if state != "ok":
                where = "" if sec is not None else " (no such anchor)"
                print(f"{state}: {readme.parent.relative_to(args.books)} #{anchor}{where}\n    > {quote[:150]}")
                if state == "missing":
                    bad = next(p for p in need if p not in page_text)
                    print(diverge(page_text, bad))
    print(f"{sum(counts.values())} quotes: {counts['ok']} ok, {counts['spacing']} spacing, {counts['elsewhere']} elsewhere, "
          f"{counts['missing']} missing, {counts['unchecked']} unchecked (page is not HTML)")
    return 1 if counts["missing"] else 0


if __name__ == "__main__":
    sys.exit(main())
