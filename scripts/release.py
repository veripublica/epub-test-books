# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Barış Kayadelen (veripublica) and contributors
"""The release step: index, checks and the download bundle.

    python3 scripts/release.py index  vX.Y.Z          write books/INDEX.md and books/index.json
    python3 scripts/release.py check  vX.Y.Z [--full] fail if anything is stale for that release
    python3 scripts/release.py bundle vX.Y.Z OUTDIR   write the release assets into OUTDIR
    python3 scripts/release.py lint                   the checks that need no release name (CI, every PR)

The index names the release it was made for. `check` fails when the
committed index was made for another release or differs from what `index`
would write now, so a release can never ship with a stale index (CONTRIBUTING
§7). `check` without `--full` needs only Python, and CI runs it; `--full`
also rebuilds every book, and runs a verifier again where its result can have
changed since the last release: on a book that is new or has other bytes, and
on every book when the verifier's version is new. It needs epubveri, epubcheck
and the last release's tag. The same book and the same version give the same
result, so nothing else is run.

Release assets: `epub-test-books-vX.Y.Z.zip` and
`epub-test-books-vX.Y.Z.tar.gz`, with the same files in the same order: in
one folder, every book, named `<spec>--<anchor>--<set>--<valid|invalid>.epub`
(templates: `templates--<name>--valid.epub`) so that no two collide and the
expected verdict shows in the name, the index and the licence files. Both
are reproducible like the books: fixed times, owners and order, and no time
or name in the gzip header. Single books are not release assets; INDEX.md
links each book at the tag.

`books/DIFFERENCES.md` lists only the books where a verifier differs from
the expected result, grouped by marks and by where the book sits, and
`epub-test-books-vX.Y.Z-differences.zip` / `.tar.gz` hold only those books,
so that a tool's maintainers can test the differences without the rest.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import check as verifiers

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "books"
REPO = "https://github.com/veripublica/epub-test-books"
CREDIT = ("EPUB test books © veripublica contributors, CC BY 4.0, " + REPO)
ZIP_TIME = (1980, 1, 1, 0, 0, 0)
TAR_TIME = 315532800                                     # 1980-01-01T00:00:00Z, the zip's time
SECTIONS = ROOT / "scripts/lib/spec-sections.json"     # written by spec-sections.py
RULES = ROOT / "scripts/lib/epubveri-rules.json"         # written by epubveri-rules.py
LEVELS = ("FATAL", "ERROR", "WARNING", "INFO", "USAGE")


# --- reading the library ---------------------------------------------------

def vkey(v: str) -> tuple:
    return tuple(int(x) if x.isdigit() else x for x in re.split(r"[.+-]", v))


def field(text: str, name: str) -> str | None:
    m = re.search(rf"^- {re.escape(name)}: (.+)$", text, re.M)
    return m.group(1).strip() if m else None


def section_first_paragraph(text: str, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}\s*$\n+(.*?)(?:\n\s*\n|\Z)", text,
                  re.M | re.S)
    return " ".join(m.group(1).split()) if m else ""


CLAUSE_LINK = re.compile(r"\[([^\]]*)\]\((https?://[^)\s]+)\)(?: \(((?:[^;()]|\([^)]*\))+)|,\s+(\d+(?:\.\d+)+))?")


def clause_links(text: str) -> list[tuple[str, str, str, str]]:
    """(link text, URL, what the parentheses after it say, the section number
    after it) for each specification section that the README's Clause section
    links, in order, each once."""
    m = re.search(r"^## Clause\s*$\n(.*?)(?=^## )", text, re.M | re.S)
    prose = re.sub(r"^>.*$", "", m.group(1), flags=re.M) if m else ""
    out: dict = {}
    for link in CLAUSE_LINK.findall(re.sub(r"(?<!\n)\n(?!\n)", " ", prose)):
        if not link[1].startswith("https://github.com/"):
            out.setdefault(link[1] if "#" in link[1] else link, link)
    return list(out.values())


def clauses(text: str, sections: dict) -> list[dict]:
    """{"url", "section", "title"} for each of clause_links. A link with no
    anchor says its section in its own text ("section 3.1")."""
    out = []
    for label, url, after, number in clause_links(text):
        known = sections.get(url)
        if known is None and "#" in url:
            known = {"section": None, "title": None}        # release check reports it
        elif known is None:
            m = re.match(r"(?:section )?(\d+(?:\.\d+)*)(?: (.+))?$", label)
            known = ({"section": m.group(1), "title": m.group(2) or after or None} if m
                     else {"section": number or None, "title": label})
        out.append({"url": url, **known})
    return out


def verifier(folder: Path, stem: str, tool: str) -> dict | None:
    files = sorted(folder.glob(f"{stem}.{tool}-*.txt"),
                   key=lambda p: vkey(p.name[len(stem) + len(tool) + 2:-4]))
    if not files:
        return None
    f = files[-1]
    text = f.read_text(encoding="utf-8")
    if tool == "epubveri":
        codes = re.findall(rf"^({'|'.join(LEVELS)}) ([A-Z]+[-_]\d+[a-z]?)", text, re.M)
    else:
        codes = re.findall(rf"^({'|'.join(LEVELS)})\(([A-Z]+[-_]\d+[a-z]?)\)", text, re.M)
    valid = not any(level in ("FATAL", "ERROR") for level, _ in codes)
    # The exit code the run recorded: problems() checks that it agrees with the
    # verdict read from the messages, so a message id the pattern misses shows.
    m = re.search(r"\[exit (\d+)\]\s*$", text)
    return {
        "version": f.name[len(stem) + len(tool) + 2:-4],
        "verdict": "valid" if valid else "invalid",
        "messages": [f"{level} {code}" for level, code in codes],
        "output": f.relative_to(ROOT).as_posix(),
        "exit": int(m.group(1)) if m else None,
    }


def verdict_word(expected: str | None) -> str:
    """'valid' or 'invalid', from the README's Expected line."""
    word = (expected or "").split(",")[0].split()[0:1]
    return word[0].lower() if word and word[0].lower() in ("valid", "invalid") else "unknown"


A11Y_FINDING = re.compile(r"^  (A11Y-\d+): ", re.M)
A11Y_EXPECTED = re.compile(r"A11Y-\d+|sec-[\w-]+")   # an epubveri id, or the clause where it has no rule
A11Y_STANDARD = {"epub-a11y-1.1": "EPUB Accessibility 1.1"}


def accessibility(folder: Path, stem: str, text: str) -> dict | None:
    """The accessibility result of a set under books/epub-a11y-*/, beside the
    EPUB result: the findings the README expects and those of the newest
    epubveri output. None for every other book. `expected` is None when the
    README's line is missing or cannot be read."""
    standard = A11Y_STANDARD.get(folder.relative_to(BOOKS).parts[0])
    if standard is None:
        return None
    line = field(text, "Accessibility") or ""
    ids = [w.strip() for w in line.split(",")]
    expected = [] if line == "no finding" else ids if all(A11Y_EXPECTED.fullmatch(i) for i in ids) else None
    out = {"standard": standard, "expected": expected,
           "marked": {"epubveri": marked(field(text, "Accessibility marks"))["epubveri"]}, "epubveri": None}
    files = sorted(folder.glob(f"{stem}.{verifiers.A11Y}-*.txt"),
                   key=lambda p: vkey(p.name[len(stem) + len(verifiers.A11Y) + 2:-4]))
    if files:
        run = files[-1].read_text(encoding="utf-8")
        out["epubveri"] = {
            "version": files[-1].name[len(stem) + len(verifiers.A11Y) + 2:-4],
            "findings": A11Y_FINDING.findall(run),
            "output": files[-1].relative_to(ROOT).as_posix(),
        }
        # A run that printed no accessibility report is not "no finding".
        if not re.search(r"^Accessibility \(", run, re.M):
            out["epubveri"]["findings"] = None
    return out


OPS2 = "https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm"
OPF2 = "https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm"
EPUB33 = "https://www.w3.org/TR/epub-33/"
# The names a README's '- Deprecated:' line may use, by the EPUB version the
# book targets, with the section that calls the feature deprecated (#1084). A
# feature that only a later version deprecates does not count.
DEPRECATED = {
    "2.0.1": {
        "tours": f"{OPF2}#Section2.5",
        "dc-metadata": f"{OPF2}#Section2.2",
        "x-metadata": f"{OPF2}#Section2.2",
        "style attribute": f"{OPS2}#Section1.3.5",
        "text/x-oeb1-css": f"{OPS2}#Section1.3.5",
        "text/x-oeb1-document": f"{OPS2}#Section1.4.1.2",
    },
    "3.3": {
        "epub:switch": f"{EPUB33}#sec-xhtml-content-switch",
        "epub:trigger": f"{EPUB33}#sec-xhtml-epub-trigger",
        "rendition:spread portrait": f"{EPUB33}#spread",
        "rendition:spread-portrait": f"{EPUB33}#spread-overrides",
        "rendition:viewport": f"{EPUB33}#viewport",
        "-epub-text-combine": f"{EPUB33}#sec-css-prefixed",
        "-epub-text-orientation: vertical-right": f"{EPUB33}#sec-css-prefixed",
    },
}


def deprecated(text: str) -> list[str]:
    """The deprecated features the book tests, from the README's line."""
    return [w.strip() for w in (field(text, "Deprecated") or "").split(",") if w.strip()]


TREE_EPUB = {"epub-2.0.1": "2.0.1", "epub-3.3": "3.3", "epub-3.4": "3.4"}


def epub_version(book: Path) -> str:
    """The EPUB version whose rules give the book's expected result: the tree's
    for books/epub-*/ (some of those books are broken on purpose and cannot be
    read), else the package document's (EPUB 2 or 3.3) for the CSS trees and
    the templates."""
    tree = book.relative_to(BOOKS).parts[0]
    if tree in TREE_EPUB:
        return TREE_EPUB[tree]
    with zipfile.ZipFile(book) as z:
        container = z.read("META-INF/container.xml").decode("utf-8")
        opf = re.search(r'full-path="([^"]+)"', container).group(1)
        version = re.search(r'<package\b[^>]*\bversion="([^"]+)"', z.read(opf).decode("utf-8")).group(1)
    return "2.0.1" if version.startswith("2") else "3.3"


def marked(marks: str | None) -> dict:
    """'epubcheck: missed, wrong error' -> {'epubveri': [], 'epubcheck': ['missed', 'wrong error']}."""
    out = {"epubveri": [], "epubcheck": []}
    for part in (marks or "").split(";"):
        tool, _, words = part.partition(":")
        if tool.strip() in out:
            out[tool.strip()] = [w.strip() for w in words.split(",") if w.strip()]
    return out


def asset_name(book: Path, expected: str | None) -> str:
    parts = book.parent.relative_to(BOOKS).parts
    if parts[0] == "templates":
        base = ["templates", parts[-1]]
    else:
        base = [parts[0], parts[-2], parts[-1]]      # spec, anchor, set
    if book.stem != parts[-1]:
        base.append(book.stem)
    base.append(verdict_word(expected))
    return "--".join(base) + ".epub"


def with_rules(t: dict | None, book: str, rules: dict) -> dict | None:
    """epubveri's entry with `findings`: each message as level, id and, where
    epubveri names one, rule. None when the rules are not from this output."""
    if t is None:
        return None
    keys = rules.get("rules", {}).get(book, [])
    if rules.get("version") != t["version"] or len(keys) != len(t["messages"]):
        return {**t, "findings": None}
    out = []
    for message, rule in zip(t["messages"], keys):
        level, code = message.split(" ")
        out.append({"level": level, "id": code, **({"rule": rule} if rule else {})})
    return {**t, "findings": out}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def library() -> list[dict]:
    entries = []
    sections, rules = load(SECTIONS), load(RULES)
    readmes = sorted(BOOKS.rglob("README.md"),
                     key=lambda r: (r.parent.parts[len(BOOKS.parts)] != "templates", r))
    for readme in readmes:
        folder = readme.parent
        if folder == BOOKS:
            continue
        text = readme.read_text(encoding="utf-8")
        for book in sorted(folder.glob("*.epub")):
            title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
            issue = field(text, "Issue")
            m = re.search(r"\((https://[^)]+)\)", issue or "")
            expected = field(text, "Expected")
            cited = clauses(text, sections)
            entries.append({
                "path": folder.relative_to(ROOT).as_posix(),
                "book": book.relative_to(ROOT).as_posix(),
                "asset": asset_name(book, expected),
                "sha256": hashlib.sha256(book.read_bytes()).hexdigest(),
                "title": title,
                "question": section_first_paragraph(text, "Question")
                            or section_first_paragraph(text, "Expected result"),
                "clause": cited[0] if cited else None,
                "other_clauses": cited[1:],
                "epub": epub_version(book),
                "expected_verdict": verdict_word(expected),
                "expected": expected,
                "marks": field(text, "Marks"),
                "marked": marked(field(text, "Marks")),
                "deprecated": deprecated(text),
                "accessibility": accessibility(folder, book.stem, text),
                "asked_by": field(text, "Asked for by"),
                "issue": m.group(1) if m else None,
                "issue_field": issue,
                "epubveri": with_rules(verifier(folder, book.stem, "epubveri"),
                                       book.relative_to(ROOT).as_posix(), rules),
                "epubcheck": verifier(folder, book.stem, "epubcheck"),
            })
    return entries


# --- index -------------------------------------------------------------------

def render(version: str, entries: list[dict]) -> tuple[str, str]:
    books = [{k: ({kk: vv for kk, vv in v.items() if kk != "exit"} if isinstance(v, dict) else v)
              for k, v in e.items() if k != "issue_field"} for e in entries]
    data = {"release": version, "repository": REPO, "credit": CREDIT,
            "books": books}
    js = json.dumps(data, indent=2, ensure_ascii=False) + "\n"

    def tool(t: dict | None) -> str:
        if not t:
            return "not run"
        msgs = ", ".join(t["messages"]) or "no finding"
        return f"{t['verdict']} ({msgs})"

    dl = f"{REPO}/releases/download/{version}"
    raw = f"{REPO}/raw/{version}"
    rows = []
    for e in entries:
        link = f"[{e['title']}]({REPO}/blob/{version}/{e['path']}/README.md)"
        issue = f"[#{e['issue'].rsplit('/', 1)[-1]}]({e['issue']})" if e["issue"] else ""
        expected = e["expected"]
        if e["accessibility"]:
            expected += "; accessibility: " + (", ".join(e["accessibility"]["expected"]) or "no finding")
            if e["accessibility"]["marked"]["epubveri"]:
                expected += f" (epubveri: {', '.join(e['accessibility']['marked']['epubveri'])})"
        rows.append(
            f"| {link} | {expected} | {tool(e['epubveri'])} | "
            f"{tool(e['epubcheck'])} | {e['marks']} | {', '.join(e['deprecated'])} | {issue} | "
            f"[.epub]({raw}/{e['book']}) |")
    md = f"""# Index of books

Release {version}. This page is generated by `scripts/release.py`; do not
edit it by hand. The same list, for programs, is in `index.json`.

Every book shows one thing. The expected result comes from the
specification; the verifier columns are what each tool says, with the
version in its README. A mark says where a tool differs from the expected
result. "Deprecated" names the feature a book tests when the EPUB version it
targets calls that feature deprecated.

A book under `epub-a11y-1.1` has a second expected result, for accessibility:
the findings an accessibility check should give. It is separate from the EPUB
result, and "no finding" does not mean that the book is accessible. A finding
that epubveri has no rule for is named by its clause, such as `sec-page-list`.

All books in one download, with the same files in each:
[epub-test-books-{version}.zip]({dl}/epub-test-books-{version}.zip) or
[epub-test-books-{version}.tar.gz]({dl}/epub-test-books-{version}.tar.gz)

| Book | Expected | epubveri | epubcheck | Marks | Deprecated | Issue | Download |
|------|----------|----------|-----------|-------|------------|-------|----------|
""" + "\n".join(rows) + f"""

{CREDIT}
"""
    return md, js


MARK_ORDER = ("missed", "wrong error", "spec unclear", "intended")
MARK_MEANING = {
    "missed": ("the tool does not report the defect the book was built for; it may still call "
               "the book invalid for another reason"),
    "wrong error": "the tool reports an error that the specification rules out",
    "spec unclear": "the specification is unclear, and the book follows epubcheck",
    "intended": "the tool differs from the specification on purpose",
}


def differs(e: dict) -> bool:
    return bool(e["marked"]["epubveri"] or e["marked"]["epubcheck"])


def group_name(e: dict) -> str:
    parts = e["path"].split("/")
    return f"{parts[1]} / {parts[2]}" if parts[1].startswith("epub-") else parts[1]


def render_differences(version: str, entries: list[dict]) -> str:
    rows = [e for e in entries if differs(e)]
    dl = f"{REPO}/releases/download/{version}"
    raw = f"{REPO}/raw/{version}"

    def tool(t: dict | None) -> str:
        if not t:
            return "not run"
        return f"{t['verdict']} ({', '.join(t['messages']) or 'no finding'})"

    def clause(e: dict) -> str:
        c = e["clause"]
        if not c:
            return ""
        num = f"{c['section']} " if c.get("section") else ""
        return f"[{num}{c['title'] or c['url'].rsplit('#', 1)[-1]}]({c['url']})"

    def row(e: dict) -> str:
        link = f"[{e['title']}]({REPO}/blob/{version}/{e['path']}/README.md)"
        issue = f"[#{e['issue'].rsplit('/', 1)[-1]}]({e['issue']})" if e["issue"] else ""
        return (f"| {link} | {clause(e)} | {e['expected_verdict']} | {tool(e['epubcheck'])} | "
                f"{tool(e['epubveri'])} | {issue} | [.epub]({raw}/{e['book']}) |")

    head = "| Book | Clause | Expected | epubcheck | epubveri | Issue | Download |\n|---|---|---|---|---|---|---|\n"
    counts = []
    for name in ("epubcheck", "epubveri"):
        marked = [e for e in rows if e["marked"][name]]
        ver = next((e[name]["version"] for e in entries if e[name]), "?")
        per = ", ".join(f"{sum(m in e['marked'][name] for e in marked)} {m}"
                        for m in MARK_ORDER if any(m in e["marked"][name] for e in marked))
        by_epub = ", ".join(f"{sum(e['epub'] == v for e in marked)} EPUB {v}"
                            for v in ("3.3", "3.4", "2.0.1") if any(e["epub"] == v for e in marked))
        counts.append(f"| {name} {ver} | {len(marked)} | {per or '0'} | {by_epub or '-'} |")
    out = [f"""# Books where a verifier differs from the specification

Release {version}. This page is generated by `scripts/release.py`; do not
edit it by hand. It lists only the {len(rows)} of the {len(entries)} books
where epubcheck or epubveri gives a result other than the expected one.
Every other book is in [`INDEX.md`](./INDEX.md).

The expected result comes from the specification, before any tool runs. Each
book's README quotes the clause, explains the expected result and says why a
tool is marked. A book can carry two marks. The marks mean:

""" + "\n".join(f"- **{m}:** {MARK_MEANING[m]}." for m in MARK_ORDER) + f"""

| Verifier | Books marked | Marks | By EPUB version |
|---|---|---|---|
""" + "\n".join(counts) + f"""

**To test only these books,** download
[epub-test-books-{version}-differences.zip]({dl}/epub-test-books-{version}-differences.zip) or
[epub-test-books-{version}-differences.tar.gz]({dl}/epub-test-books-{version}-differences.tar.gz)
(the same files in each). Or take the list from `index.json`:

```sh
jq -r '.books[] | select((.marked.epubcheck + .marked.epubveri) | length > 0) | .book' books/index.json
```

The groups below follow the library's folders: the specification, and for
EPUB the area (`ocf`, `package`, `content` and so on). A rule a maintainer
wants to discuss usually sits in one group.
"""]
    for name in ("epubcheck", "epubveri"):
        for m in MARK_ORDER:
            sel = [e for e in rows if m in e["marked"][name]]
            if not sel:
                continue
            out.append(f"## {name}: {m} ({len(sel)})\n")
            groups: dict[str, list[dict]] = {}
            for e in sel:
                groups.setdefault(group_name(e), []).append(e)
            for g in sorted(groups):
                out.append(f"### {g} ({len(groups[g])})\n\n" + head + "\n".join(row(e) for e in groups[g]) + "\n")
    out.append(CREDIT + "\n")
    return "\n".join(out)


def problems(entries: list[dict], release: bool = False) -> list[str]:
    """Consistency problems. Between releases an issue may still be
    'pending' (it is opened with the next push); a release needs every link."""
    out = []
    names = [e["asset"] for e in entries]
    for n in sorted({n for n in names if names.count(n) > 1}):
        out.append(f"asset name used twice: {n}")
    for e in entries:
        for key in ("expected", "marks"):
            if not e[key]:
                out.append(f"{e['path']}: README has no '- {key.capitalize()}:' line")
        if e["expected"] and verdict_word(e["expected"]) == "unknown":
            out.append(f"{e['path']}: the Expected line must start with 'valid' or 'invalid'")
        for t in ("epubveri", "epubcheck"):
            if not e[t]:
                out.append(f"{e['book']}: no {t} output")
            elif e[t]["exit"] is not None and (e[t]["exit"] != 0) != (e[t]["verdict"] == "invalid"):
                out.append(f"{e[t]['output']}: messages read as {e[t]['verdict']}, "
                           f"but the run exited {e[t]['exit']} (a message id the pattern missed?)")
            else:
                # A verdict that differs from the expected one needs its mark.
                # (A mark with the same verdict is fine: a missed warning.)
                need = {("invalid", "valid"): "missed",
                        ("valid", "invalid"): "wrong error"}.get((e["expected_verdict"], e[t]["verdict"]))
                if need and not {need, "intended", "spec unclear"} & set(e["marked"][t]):
                    out.append(f"{e['path']}: {t} says {e[t]['verdict']}, expected "
                               f"{e['expected_verdict']}, but '- Marks:' has no '{t}: {need}' (or intended, or spec unclear)")
        if e["marks"] and e["marks"] != "none" and not any(e["marked"].values()):
            out.append(f"{e['path']}: cannot read '- Marks: {e['marks']}' (want 'tool: mark, mark; tool: mark')")
        a11y = e["accessibility"]
        if a11y:
            got = a11y["epubveri"]
            if a11y["expected"] is None:
                out.append(f"{e['path']}: the '- Accessibility:' line must be 'no finding' or a list of A11Y ids or clauses")
            elif not got or got["findings"] is None:
                out.append(f"{e['book']}: no accessibility output")
            elif a11y["marked"]["epubveri"] not in ([], ["missed"]):
                out.append(f"{e['path']}: '- Accessibility marks:' can only be 'epubveri: missed'")
            elif a11y["marked"]["epubveri"]:
                # Missed: it reports a part of what is expected, and nothing else.
                if not set(got["findings"]) < set(a11y["expected"]):
                    out.append(f"{e['path']}: marked as missed for accessibility, but epubveri reports "
                               f"{got['findings'] or 'nothing'}, expected {a11y['expected'] or 'none'}")
            elif sorted(got["findings"]) != sorted(a11y["expected"]):
                out.append(f"{e['path']}: accessibility findings {got['findings'] or 'none'}, "
                           f"expected {a11y['expected'] or 'none'}")
        for name in e["deprecated"]:
            if name not in DEPRECATED.get(e["epub"], {}):
                out.append(f"{e['path']}: '- Deprecated: {name}' is not a feature that release.py lists "
                           f"as deprecated in EPUB {e['epub']}")
        if e["path"].split("/")[1] != "templates" and not e["issue"]:
            if release or (e.get("issue_field") or "").strip() != "pending":
                out.append(f"{e['path']}: README has no issue link")
        if release:
            if e["epubveri"] and e["epubveri"]["findings"] is None:
                out.append(f"{e['book']}: no epubveri rules for {e['epubveri']['version']}: run scripts/epubveri-rules.py")
            for c in [e["clause"], *e["other_clauses"]]:
                if c and "#" in c["url"] and not c["title"]:
                    out.append(f"{e['path']}: no section for {c['url']}: run scripts/spec-sections.py")
        if e["path"].split("/")[1] != "templates" and not e["clause"]:
            out.append(f"{e['path']}: the Clause section links no specification")
    return out


def cmd_index(version: str) -> None:
    entries = library()
    bad = problems(entries, release=True)
    if bad:
        raise SystemExit("\n".join(bad))
    md, js = render(version, entries)
    (BOOKS / "INDEX.md").write_text(md, encoding="utf-8")
    (BOOKS / "index.json").write_text(js, encoding="utf-8")
    (BOOKS / "DIFFERENCES.md").write_text(render_differences(version, entries), encoding="utf-8")
    print(f"books/INDEX.md, books/index.json, books/DIFFERENCES.md: {len(entries)} books, {version}")


# --- check -------------------------------------------------------------------

def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def last_release(version: str) -> str:
    """The newest release tag before `version` in this commit's history."""
    return git("describe", "--tags", "--abbrev=0", "--match", "v*",
               "--exclude", version, "HEAD").strip()


def to_verify(base: str, folders: list[Path]) -> list[tuple[Path, str]]:
    """The (folder, verifier) pairs whose result can differ from release `base`:
    a book there is new or has other bytes, or its output for the installed
    version is missing, new or edited."""
    changed = set(git("diff", "--name-only", "-z", base, "--", "books").split("\0"))
    changed |= set(git("ls-files", "-o", "-z", "--", "books").split("\0"))
    installed = {tool: verifiers.installed(tool) for tool in verifiers.ALL}
    pairs = []
    for folder in folders:
        books = sorted((ROOT / folder).glob("*.epub"))
        for tool in verifiers.tools_for(folder):
            ver = installed[tool]
            outputs = [b.with_name(f"{b.stem}.{tool}-{ver}.txt") for b in books]
            if (any(f.relative_to(ROOT).as_posix() in changed for f in books + outputs)
                    or not all(f.exists() for f in outputs)):
                pairs.append((folder, tool))
    return pairs


def rebuild(script: Path) -> None:
    subprocess.run([sys.executable, str(script)], check=True, stdout=subprocess.DEVNULL)


def verify(pair: tuple[Path, str]) -> str | None:
    folder, tool = pair
    r = subprocess.run([sys.executable, str(ROOT / "scripts/check.py"),
                        str(ROOT / folder), "--tool", tool], capture_output=True, text=True)
    if r.returncode or ": written" in r.stdout:
        return (f"{folder}: the {tool} output is not current "
                f"({(r.stdout + r.stderr).strip().splitlines()[-1]})")
    return None


def cmd_check(version: str, full: bool) -> None:
    bad: list[str] = []
    if not re.fullmatch(r"v\d+\.\d+\.\d+", version):
        bad.append(f"{version}: not a vMAJOR.MINOR.PATCH tag")
    entries = library()
    bad += problems(entries, release=True)
    md, js = render(version, entries)
    for name, want in (("INDEX.md", md), ("index.json", js),
                       ("DIFFERENCES.md", render_differences(version, entries))):
        f = BOOKS / name
        if not f.exists():
            bad.append(f"books/{name} is missing: run `release.py index {version}`")
            continue
        have = f.read_text(encoding="utf-8")
        if have != want:
            made_for = re.search(r'"release": "([^"]+)"|^Release (\S+)\.', have, re.M)
            for_ = next((g for g in (made_for.groups() if made_for else ()) if g), "?")
            bad.append(f"books/{name} is stale (made for {for_}, release is "
                       f"{version}, or a book changed): run `release.py index {version}`")
    if full:
        before = {e["book"]: e["sha256"] for e in entries}
        cores = os.cpu_count() or 1
        with ThreadPoolExecutor(max(1, cores - 2)) as pool:
            list(pool.map(rebuild, sorted((ROOT / "scripts").rglob("build.py"))))
        for e in library():
            if before.get(e["book"]) != e["sha256"]:
                bad.append(f"{e['book']}: a rebuild changed its bytes")
        base = last_release(version)
        folders = sorted({Path(e["path"]) for e in entries})
        pairs = to_verify(base, folders)
        for tool in verifiers.ALL:
            have = sum(tool in verifiers.tools_for(f) for f in folders)
            print(f"{tool}: {sum(t == tool for _, t in pairs)} of {have} "
                  f"folders to run, the rest as in {base}", flush=True)
        # epubcheck uses more than one core by itself, so half of them.
        with ThreadPoolExecutor(max(1, cores // 2)) as pool:
            bad += filter(None, pool.map(verify, pairs))
    if bad:
        raise SystemExit("release check failed:\n- " + "\n- ".join(bad))
    print(f"release check passed for {version}: {len(entries)} books"
          + (" (full)" if full else ""))


# --- bundle ------------------------------------------------------------------

def zinfo(name: str) -> zipfile.ZipInfo:
    zi = zipfile.ZipInfo(name, date_time=ZIP_TIME)
    zi.create_system, zi.external_attr = 3, 0o100644 << 16
    zi.compress_type = zipfile.ZIP_DEFLATED
    return zi


def bundle_files(top: str, only_differences: bool = False) -> list[tuple[str, bytes]]:
    """The files of one archive pair, in order, under one top folder."""
    files = [(f"{top}/{name}", (BOOKS / name).read_bytes())
             for name in ("INDEX.md", "DIFFERENCES.md", "index.json")]
    files += [(f"{top}/{name}", (ROOT / name).read_bytes()) for name in ("LICENSE", "NOTICE")]
    files.append((f"{top}/CREDIT.txt", (CREDIT + "\n").encode()))
    files += [(f"{top}/{e['asset']}", (ROOT / e["book"]).read_bytes())
              for e in library() if differs(e) or not only_differences]
    return files


def tar_gz(files: list[tuple[str, bytes]]) -> bytes:
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name, data in files:
            ti = tarfile.TarInfo(name)
            ti.size, ti.mtime, ti.mode = len(data), TAR_TIME, 0o644
            ti.uid = ti.gid = 0
            ti.uname = ti.gname = ""
            tar.addfile(ti, io.BytesIO(data))
    out = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0, compresslevel=9) as gz:
        gz.write(raw.getvalue())
    return out.getvalue()


def cmd_bundle(version: str, outdir: str) -> None:
    cmd_check(version, full=False)
    out = Path(outdir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for top, only in ((f"epub-test-books-{version}", False),
                      (f"epub-test-books-{version}-differences", True)):
        files = bundle_files(top, only)
        with zipfile.ZipFile(out / f"{top}.zip", "w") as z:
            for name, data in files:
                z.writestr(zinfo(name), data, compresslevel=9)
        (out / f"{top}.tar.gz").write_bytes(tar_gz(files))
        print(f"{top}.zip and {top}.tar.gz ({len(files)} files each) in {out}")


def cmd_lint() -> None:
    entries = library()
    bad = problems(entries)
    if bad:
        raise SystemExit("lint failed:\n- " + "\n- ".join(bad))
    print(f"lint passed: {len(entries)} books")


def main() -> None:
    a = sys.argv[1:]
    if a == ["lint"]:
        cmd_lint()
    elif len(a) >= 2 and a[0] == "index":
        cmd_index(a[1])
    elif len(a) >= 2 and a[0] == "check":
        cmd_check(a[1], full="--full" in a)
    elif len(a) == 3 and a[0] == "bundle":
        cmd_bundle(a[1], a[2])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
