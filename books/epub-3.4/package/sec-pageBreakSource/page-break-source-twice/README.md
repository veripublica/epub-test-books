# Two pageBreakSource metas (invalid)

- Book: `page-break-source-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/package/sec-pageBreakSource/page-break-source-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, after w3c/epub-specs#3128
- Issue: [#727](https://github.com/veripublica/epub-test-books/issues/727)
- Other clauses: none

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The navigation document has a page list with one entry. The package has two metas with the property pageBreakSource, with the values First print edition and Second print edition. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. EPUB 3.4 allows zero or one pageBreakSource, and this book has two.

## Question

The navigation document has a page list, and the package has two `pageBreakSource` metas. Does a validator reject the book?

## Clause

EPUB 3.4, [`sec-pageBreakSource`](https://www.w3.org/TR/epub-34/#sec-pageBreakSource) (D.2.9 pageBreakSource; Candidate Recommendation Draft, 1 December 2026):

> Cardinality: zero or one

## Expected result

Invalid. The cardinality of `pageBreakSource` is "zero or one", and the package has two. The values differ, so neither is a repeat of the other.

The upper limit did not change in [w3c/epub-specs#3128](https://github.com/w3c/epub-specs/issues/3128): the earlier draft said "Exactly one" or "0".

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.51.2 | `epubveri -i page-break-source-twice.epub -u --advisory` | no findings; VALID | `page-break-source-twice.epubveri-0.51.2.txt` |
| epubcheck 5.4.0 | `epubcheck page-break-source-twice.epub -u` | no findings; VALID | `page-break-source-twice.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both accept two `pageBreakSource` metas.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue: EPUB 3.4 is still a draft.

## Build

The EPUB 3 template, with a `page-list` nav of one entry (`content.xhtml#content`) in `nav.xhtml` (`scripts/lib/navvariants.py`), and two `pageBreakSource` metas in the package metadata, `First print edition` and `Second print edition`.

## History

- 2026-12-02: First version.
