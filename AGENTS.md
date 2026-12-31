# epub-test-books: detail for code agents and maintainers

`README.md` is the short introduction. This file holds the detail, and is
kept true at every release. The rules for adding a set are in
`CONTRIBUTING.md`; this file points to them rather than repeating them.

## Status

Latest release: v0.18.0 (2026-12-27). It holds the two templates and 1117
sets under `books/epub-3.3/<area>/<anchor>/<set>/`,
`books/epub-3.4/<area>/<anchor>/<set>/`,
`books/epub-2.0.1/<area>/<anchor>/<set>/` and `books/<css-spec>/<anchor>/<set>/`:
the EPUB container (`ocf`), the package document (`package`), the navigation
document (`nav`), publication resources (`resources`), content documents
(`content`), fixed layout (`layout`) and media overlays (`media-overlays`) in
EPUB 3; OCF 2.0.1 (`ocf`), OPS 2.0.1 (`ops`) and OPF 2.0.1 with the NCX
(`package`) in EPUB 2; and CSS as EPUB style sheets use it (`css-syntax-3`,
`selectors-4`, `css-namespaces-3`, `css-cascade-5`, `css-conditional-3`,
`css-fonts-4`, `css-pseudo-4`, `css-animations-1`, `css-page-3`). The
`epub-3.4` tree holds sets that follow the EPUB 3.4 draft for rules no open
w3c/epub-specs issue is about (CONTRIBUTING §2, #704). Cases where the
specification and the verifiers disagree are listed in issue #27 until they
are settled. `books/INDEX.md`
lists every book on one page, and `books/index.json` holds the same list for
programs.

## Scope

A library of small EPUBs for testing EPUB tools, one question per book: mostly
the tools that check or change books (validators, converters, fixers), and
reading apps where a book's behaviour matters. Each book shows one thing,
either a rule from the EPUB or CSS specifications or a defect pattern seen in
real books, and nothing else, so a tool's result on it can be read without
guessing. Many books are broken on purpose.

W3C's [EPUB tests](https://w3c.github.io/epub-tests/) cover reading systems,
judged by a person reading each book. This library is about tools, and
records what two validators say about each book.

Rules every book follows:

- **One question per book,** built from a template that raises no finding
  (CONTRIBUTING §2).
- **The specification decides.** The expected result is written in the set's
  issue, from the quoted clause, before any tool runs (CONTRIBUTING §1).
- **Two verifiers, exact versions.** epubveri and epubcheck run on every
  book; each output is kept under its version; every difference from the
  expected result is marked intended, spec unclear (followed epubcheck),
  missed, or wrong error (CONTRIBUTING §4).
- **No commercial content.** Books are built from scratch, or reduced from a
  real book (CONTRIBUTING §3).
- **Each book explains itself** in its first document, "About this book".
- **Reproducible.** The same sources give the same bytes.

## What it declines to do

- **No whole books,** and no commercial titles or publishers named or linked
  in an issue, commit or README.
- **No fonts, and no images except generated ones,** in reduced books.
- **No books from pull requests.** A PR that brings a book is turned into an
  issue; the book is rebuilt from a template.
- **No tool's rule id as a key.** Sets are filed by specification clause;
  rule ids appear only in the set README. The accessibility sets name their
  expected findings by epubveri's `A11Y-nnn` ids, because there is no shared
  list; each README quotes the clause behind the id. A finding that epubveri
  has no rule for is named by its clause (`sec-page-list`).
- **No settling by bundle** (CONTRIBUTING §6).
- **No set on unsettled specification text.** It waits (CONTRIBUTING §4).
- **No executable files under `books/`.**

## Layout

```
books/                          CC BY 4.0
  templates/
    epub3-minimal/              EPUB 3.3, zero findings
    epub2-minimal/              EPUB 2.0.1, zero findings
  epub-3.3/<area>/<anchor>/<set>/
  epub-3.4/<area>/<anchor>/<set>/   EPUB 3.4 draft, settled rules only
  epub-2.0.1/<area>/<anchor>/<set>/
  epub-a11y-1.1/<anchor>/<set>/     accessibility, with a second expected result
  css-<module>/<anchor>/<set>/
  bundles/                      generated from verified sets
  INDEX.md, index.json          generated at each release (scripts/release.py)
  DIFFERENCES.md                the books a verifier differs on, same release
scripts/                        AGPL-3.0-only
  lib/epubbook.py               shared builder: metadata, about.xhtml, ZIP
  lib/zippatch.py               byte changes made to a finished ZIP
  lib/rawzip.py                 a ZIP writer that controls every header field,
                                ZIP encryption included
  lib/minifont.py               a two-glyph TrueType font, and font obfuscation
  lib/ocfvariants.py            the OCF sets' containers, one function each
  lib/packagevariants.py        the package sets' changes to package.opf
  lib/navvariants.py            the navigation sets' changes to nav.xhtml
  lib/resourcevariants.py       extra items and small edits for resource and content sets
  lib/epub2variants.py          the EPUB 2 sets' changes to package.opf and toc.ncx
  lib/layoutvariants.py         the fixed-layout form of the EPUB 3 template, and
                                the layout sets' changes to it
  lib/a11yvariants.py           the accessibility sets' changes to the two templates
  lib/opsvariants.py            the OPS 2.0.1 content document sets' pieces
  lib/minijpeg.py, minimedia.py generated JPEG, BMP, XBM and WAV files
  lib/encodedmedia.py           AVIF, JPEG XL and MP4 audio made once with
                                outside encoders, kept as bytes
  check.py                      runs both verifiers, keeps their outputs
  release.py                    index, release check, download bundle
  spec-sections.py              looks up the section number and title of every
                                linked clause (lib/spec-sections.json)
  epubveri-rules.py             records epubveri's rule key per message
                                (lib/epubveri-rules.json)
  spec-quotes.py                checks every Clause quote against its live
                                specification page (needs the network)
  templates/<template>/build.py builds a template; package() for sets
  <same path as the set>/build.py
```

- `<area>` is the part of the specification (`ocf`, `package`, `content`,
  `nav`, …); `<anchor>` is the section's stable anchor in the specification,
  not its number, because numbers change between versions.
- A set that touches more than one clause goes under its main clause, and
  its README lists the others.

### A set folder

- `README.md` with these sections: a header list (book, build script,
  origin, who asked, issue, other clauses); **About this book** (the text
  that goes into the book); **Question**; **Clause** (quoted, with links);
  **Expected result**; **Verifier results** (table with versions, commands
  and output files; the marks); **Other readers** (optional: what common ZIP
  or EPUB readers do with it); **Build**; **History** (`- YYYY-MM-DD: what
  changed and why`).
- The book or books, `<set>.epub`.
- One output per verifier run: `<book>.epubveri-<version>.txt`,
  `<book>.epubcheck-<version>.txt`. Never edited after they are published;
  replaced only when a correction rebuilds the book at the same verifier
  version (CONTRIBUTING §5). A set under `epub-a11y-1.1` has one more,
  `<book>.accessibility-epubveri-<version>.txt`.

### Inside a book (EPUB 3)

`mimetype`, `META-INF/container.xml`, `OEBPS/package.opf`,
`OEBPS/about.xhtml` (first in the spine), `OEBPS/content.xhtml` (the
document a set changes), `OEBPS/nav.xhtml` (not in the spine). EPUB 2 has
`OEBPS/toc.ncx` in place of the navigation document. The templates' READMEs
list every part and its clause.

Metadata in every book: a `urn:uuid:` (UUID v5 of
`https://github.com/veripublica/epub-test-books/books/<set path>`); title;
`en`; `dc:creator` and `dc:publisher` `veripublica`; `dc:contributor` (who
asked for the set); `dc:date` and `dcterms:modified` from the README's
History; `dc:description` (the question); `dc:subject`; `dc:rights` (the
credit line); `dc:source` (the repository); `belongs-to-collection`
`epub-test-books` with `collection-type` `set` (EPUB 3 only); EPUB
Accessibility 1.1 discovery metadata. A set that tests one of these changes
it on purpose and says so.

## Commands

Python 3, standard library only (tested with 3.14).

```sh
python3 scripts/templates/epub3-minimal/build.py           # build a template
python3 scripts/<set path>/build.py                        # build a set
python3 scripts/check.py books/<set path>                  # run both verifiers
```

```sh
python3 scripts/release.py lint                            # what CI runs on every PR
python3 scripts/spec-sections.py                           # clause sections, needs the network
python3 scripts/epubveri-rules.py                          # epubveri's rule per message
python3 scripts/release.py index vX.Y.Z                    # regenerate the index
python3 scripts/release.py check vX.Y.Z --full             # the gate before a tag
python3 scripts/release.py bundle vX.Y.Z <outdir>          # the release assets
```

`check.py` writes `<book>.<tool>-<version>.txt` next to each book. If an
output for that version already exists and the new run differs, it stops
instead of overwriting. One difference is allowed: epubcheck 5.4.0 lists the
patterns of a "must be a string matching the regular expression" message in
no fixed order, so a run that differs only in that order counts as unchanged.

`release.py check <tag> --full` rebuilds every book, and runs a verifier again
only on the books that are new or changed since the last release tag, or on
every book when that verifier's version is new. It needs the tags in the
clone. `check.py <folder> --tool <name>` runs one verifier.

Verifiers: [epubveri](https://github.com/veripublica/epubveri) (latest
release) run as `epubveri -i <book> -u --advisory`;
[epubcheck](https://github.com/w3c/epubcheck) (latest release, 5.4.0 at
present) run as `epubcheck <book> -u`. Without `-u`, usage-level messages
are hidden by both.

## Using the books

Read them in place; do not copy them into your repository.

- **In CI:** check out a release tag (`repository: veripublica/epub-test-books`,
  `ref: v0.18.0`). Pin a tag, never `main`: a new set changes what your tests
  see.
- **Locally:** one clone, read-only. Write your tool's outputs into your own
  project.
- A test suite that cannot find the books says it skipped them; it does not
  pass silently.

## Releases

Tags, `vMAJOR.MINOR.PATCH` (CONTRIBUTING §7):

- **PATCH:** documentation or script fixes that change no book and no
  expected result.
- **MINOR:** new sets, outputs or bundles.
- **MAJOR:** a book or expected result changes, a set is removed or moved, or
  a template changes.

While the version is `0.x`, a MINOR release may carry what would be MAJOR,
and its notes say so. Every changed expected result is listed in the release
notes with its issue.

The release steps are in CONTRIBUTING §7: regenerate the index for the tag,
pass `release.py check <tag> --full`, tag, then publish two assets with the
same files: `epub-test-books-<tag>.zip` and `epub-test-books-<tag>.tar.gz`.
Each holds one folder with every book, named
`<spec>--<anchor>--<set>--<valid|invalid>.epub`, the index and the licence
files. Both are reproducible. Single books are not release assets (since
v0.13.0): `INDEX.md` links each book at the tag. `DIFFERENCES.md` lists
only the books where a verifier differs from the expected result, grouped by
mark and folder, and two more archives,
`epub-test-books-<tag>-differences.zip` and `.tar.gz`, hold only those books
(since v0.13.1). CI
(`.github/workflows/check.yml`) runs `lint` on every pull request and push,
and on a tag also checks that the index was made for that tag.

Index fields per book (`index.json`): `path`, `book`, `asset`, `sha256`,
`title`, `question`, `clause`, `other_clauses`, `epub`, `expected_verdict`, `expected`, `marks`,
`marked`, `deprecated`, `accessibility`, `asked_by`, `issue`, and for `epubveri` and `epubcheck` each:
`version`, `verdict`, `messages`, `output`, and for `epubveri` also
`findings`. They come from the set README's
header lines (`- Expected:`, `- Marks:`, `- Deprecated:`, `- Asked for by:`, `- Issue:`) and
the newest verifier output files; `clause` and `other_clauses` come from the
links in its Clause section.

The fields meant for programs:

- `asset`: the book's file name inside the release archives.
- `epub`: the EPUB version whose rules give the expected result, `2.0.1`,
  `3.3` or `3.4` (the tree for `books/epub-*/`, the package document for the
  CSS trees and the templates). A checker that does not implement EPUB 3.4
  skips `3.4`.
- `expected_verdict`: `valid` or `invalid`. `expected` is the README's
  wording, which can add a note ("valid, with a warning for the space").
- `marked`: `{"epubveri": [...], "epubcheck": [...]}`, each list holding
  `missed`, `wrong error`, `intended` (the tool differs on purpose),
  `spec unclear` or nothing.
- `deprecated`: the features the book tests that the EPUB version in `epub`
  calls deprecated (`["epub:trigger"]`), or an empty list. A feature that only
  a later version deprecates is not listed. A tool that has dropped these
  features can leave the books out:
  `jq -r '.books[] | select(.deprecated == []) | .book' books/index.json`.
  The README line is optional; `release.py` holds the allowed names.
- `accessibility`: `null`, except for a set under `books/epub-a11y-1.1/`.
  There, `standard`, `expected` (the ids of the findings an accessibility
  check should give, or the clause where epubveri has no rule; an empty list is "no finding", which does not mean that
  the book is accessible), `marked` (`{"epubveri": ["missed"]}` where epubveri
  does not report an expected finding), and `epubveri` with its `version`, `findings` and
  `output`. `expected_verdict` and `marks` are about EPUB only.
- `clause`: the first specification section the README quotes, as `url` (with
  its anchor), `section` (the specification's own number, a string, or `null`)
  and `title`. The templates have `null`. Many sets need more than one section
  for their result: `other_clauses` lists the rest in README order, in the same
  form. An HTML set's `clause` is EPUB's sentence that HTML's rules apply, and
  the HTML rule itself is in `other_clauses`. Section numbers of living
  standards are those of the release day.
- `messages`: `"LEVEL ID"` strings, ids as each tool writes them
  (`HTM_058`, `OPF-007b`).
- `findings` (epubveri only): the same messages in the same order, as `level`,
  `id` and `rule`, epubveri's own key for the rule
  (`opf.content_document.malformed_absolute_url`). A message with no key has no
  `rule`.

To test a checker against a release: for each book whose `epub` it
implements, run it on `book` and compare its verdict with
`expected_verdict`. `release.py` refuses an index where a tool's verdict
differs from `expected_verdict` without the matching mark, or where the
verdict read from the messages differs from the run's exit code.

## Workflow

1. Anyone opens a **New set** issue (`.github/ISSUE_TEMPLATE/new-set.md`).
2. The maintainer settles the clause and expected result in the issue and
   builds the book from a template (`.github/pull_request_template.md` holds
   the checklist).
3. Both verifiers run; outputs are added; differences are marked.
4. The project or person who asked reviews it; the maintainer approves the
   merge, which closes the issue. The set ships in the next release.
5. Anyone may object later under the issue. A reopened issue is settled the
   same way as a new one.

A change to `README.md`, `CONTRIBUTING.md` or this process is proposed as an
issue labelled `process`.

## Licence

- `books/`, READMEs and documentation: CC BY 4.0 (`LICENSE`).
- `scripts/`: AGPL-3.0-only (`LICENSE-AGPL`).
- The books and other output the scripts produce are CC BY 4.0, whatever
  parts of the scripts they contain. Running an unmodified script places no
  duty on the user.
- `NOTICE` states the map. SPDX: `CC-BY-4.0 AND AGPL-3.0-only`.

Credit line for anyone who copies books into their own project:

```
EPUB test books © veripublica contributors, CC BY 4.0, https://github.com/veripublica/epub-test-books
```

If someone believes a book carries their work, the book is removed first and
discussed after.
