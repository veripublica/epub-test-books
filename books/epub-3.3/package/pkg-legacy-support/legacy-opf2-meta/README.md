# An EPUB 3 package with a legacy OPF 2 `meta` (valid)

- Book: `legacy-opf2-meta.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/pkg-legacy-support/legacy-opf2-meta/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1076
- Issue: [#1076](https://github.com/veripublica/epub-test-books/issues/1076)
- Other clauses: EPUB 3.3 `sec-metadata-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The EPUB 3 package document's metadata has a legacy OPF 2 meta, \<meta name="schema:accessMode" content="textual"/>, the line the EPUB 2 template carries, next to the EPUB 3 meta with the same property. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Section 5.9 lets an EPUB creator include an OPF 2 meta, the content model of metadata allows it, and it conforms to its OPF 2.0.1 definition. The EPUB 2 tree tests this meta in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features".

## Question

The EPUB 3 package document's metadata has a legacy OPF 2 `meta`, `<meta name="schema:accessMode" content="textual"/>`, the line the EPUB 2 template carries, next to the EPUB 3 `meta` with the same property. Does a validator accept it?

## Clause

EPUB 3.3, [`pkg-legacy-support`](https://www.w3.org/TR/epub-33/#pkg-legacy-support):

> EPUB creators MAY include the legacy features defined in this section for compatibility purposes with EPUB 2 reading systems.

EPUB 3.3, [`sec-metadata-elem`](https://www.w3.org/TR/epub-33/#sec-metadata-elem):

> OPF2 meta [0 or more] (legacy)

## Expected result

Valid. Section 5.9 lets an EPUB creator include an OPF 2 `meta`, the content model of `metadata` allows it, and it conforms to its OPF 2.0.1 definition. The EPUB 2 tree tests this `meta` in EPUB 2 packages; this book shows whether a checker accepts it in an EPUB 3 package. The section's note says checkers "should not alert EPUB creators about the presence of legacy features".

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i legacy-opf2-meta.epub -u --advisory` | USAGE OBS-001; VALID | `legacy-opf2-meta.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck legacy-opf2-meta.epub -u` | USAGE OBS-001; VALID | `legacy-opf2-meta.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report USAGE OBS-001, "outdated", for the OPF 2 `meta`. The note in section 5.9 says checkers "should not alert EPUB creators about the presence of legacy features"; the note is not normative, and a usage message does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The metadata has `<meta name="schema:accessMode" content="textual"/>` after `<meta property="schema:accessMode">textual</meta>` (`legacy_opf2_meta()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-20: First version.
