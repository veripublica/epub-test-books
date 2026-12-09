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
also rebuilds every book and reruns both verifiers, which needs epubveri
and epubcheck installed.

Release assets: `epub-test-books-vX.Y.Z.zip` and
`epub-test-books-vX.Y.Z.tar.gz`, with the same files in the same order: in
one folder, every book, named `<spec>--<anchor>--<set>--<valid|invalid>.epub`
(templates: `templates--<name>--valid.epub`) so that no two collide and the
expected verdict shows in the name, the index and the licence files. Both
are reproducible like the books: fixed times, owners and order, and no time
or name in the gzip header. Single books are not release assets; INDEX.md
links each book at the tag.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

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
        rows.append(
            f"| {link} | {e['expected']} | {tool(e['epubveri'])} | "
            f"{tool(e['epubcheck'])} | {e['marks']} | {issue} | "
            f"[.epub]({raw}/{e['book']}) |")
    md = f"""# Index of books

Release {version}. This page is generated by `scripts/release.py`; do not
edit it by hand. The same list, for programs, is in `index.json`.

Every book shows one thing. The expected result comes from the
specification; the verifier columns are what each tool says, with the
version in its README. A mark says where a tool differs from the expected
result.

All books in one download, with the same files in each:
[epub-test-books-{version}.zip]({dl}/epub-test-books-{version}.zip) or
[epub-test-books-{version}.tar.gz]({dl}/epub-test-books-{version}.tar.gz)

| Book | Expected | epubveri | epubcheck | Marks | Issue | Download |
|------|----------|----------|-----------|-------|-------|----------|
""" + "\n".join(rows) + f"""

{CREDIT}
"""
    return md, js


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
    print(f"books/INDEX.md, books/index.json: {len(entries)} books, {version}")


# --- check -------------------------------------------------------------------

def cmd_check(version: str, full: bool) -> None:
    bad: list[str] = []
    if not re.fullmatch(r"v\d+\.\d+\.\d+", version):
        bad.append(f"{version}: not a vMAJOR.MINOR.PATCH tag")
    entries = library()
    bad += problems(entries, release=True)
    md, js = render(version, entries)
    for name, want in (("INDEX.md", md), ("index.json", js)):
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
        for script in sorted((ROOT / "scripts").rglob("build.py")):
            subprocess.run([sys.executable, str(script)], check=True,
                           stdout=subprocess.DEVNULL)
        for e in library():
            if before.get(e["book"]) != e["sha256"]:
                bad.append(f"{e['book']}: a rebuild changed its bytes")
        for folder in sorted({Path(e["path"]) for e in entries}):
            r = subprocess.run([sys.executable, str(ROOT / "scripts/check.py"),
                                str(ROOT / folder)], capture_output=True, text=True)
            if r.returncode or "written" in r.stdout:
                bad.append(f"{folder}: verifier outputs are not current "
                           f"({(r.stdout + r.stderr).strip().splitlines()[-1]})")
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


def bundle_files(version: str) -> list[tuple[str, bytes]]:
    """The files of both archives, in order, under one top folder."""
    top = f"epub-test-books-{version}"
    files = [(f"{top}/{name}", (BOOKS / name).read_bytes()) for name in ("INDEX.md", "index.json")]
    files += [(f"{top}/{name}", (ROOT / name).read_bytes()) for name in ("LICENSE", "NOTICE")]
    files.append((f"{top}/CREDIT.txt", (CREDIT + "\n").encode()))
    files += [(f"{top}/{e['asset']}", (ROOT / e["book"]).read_bytes()) for e in library()]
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
    files = bundle_files(version)
    top = f"epub-test-books-{version}"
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
