# An EPUB 3 package with a legacy `guide` (valid)

- Book: `legacy-guide.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/pkg-legacy-support/legacy-guide/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1075
- Issue: [#1075](https://github.com/veripublica/epub-test-books/issues/1075)
- Other clauses: EPUB 3.3 `sec-package-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 3 package document has a legacy guide after spine: \<guide>\<reference type="toc" title="Contents" href="content.xhtml"/>\</guide>, the guide of the EPUB 2 set guide-valid. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Section 5.9 lets an EPUB creator include a guide, the content model of package places it after spine, and it conforms to its OPF 2.0.1 definition. The EPUB 2 tree tests guide in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features".

## Question

The EPUB 3 package document has a legacy `guide` after `spine`: `<guide><reference type="toc" title="Contents" href="content.xhtml"/></guide>`, the `guide` of the EPUB 2 set `guide-valid`. Does a validator accept it?

## Clause

EPUB 3.3, [`pkg-legacy-support`](https://www.w3.org/TR/epub-33/#pkg-legacy-support):

> EPUB creators MAY include the legacy features defined in this section for compatibility purposes with EPUB 2 reading systems.

EPUB 3.3, [`sec-package-elem`](https://www.w3.org/TR/epub-33/#sec-package-elem):

> guide [0 or 1] (legacy)

## Expected result

Valid. Section 5.9 lets an EPUB creator include a `guide`, the content model of `package` places it after `spine`, and it conforms to its OPF 2.0.1 definition. The EPUB 2 tree tests `guide` in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features".

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i legacy-guide.epub -u --advisory` | USAGE OBS-001; VALID | `legacy-guide.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck legacy-guide.epub -u` | USAGE OBS-001; VALID | `legacy-guide.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report USAGE OBS-001, "outdated", for the `guide`. The note in section 5.9 says checkers "should not alert EPUB creators about the presence of legacy features"; the note is not normative, and a usage message does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The package document has `<guide><reference type="toc" title="Contents" href="content.xhtml"/></guide>` after the spine (`legacy_guide()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
