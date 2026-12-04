# pageBreakSource in a book with no page list (valid)

- Book: `page-break-source-no-page-list.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/package/sec-pageBreakSource/page-break-source-no-page-list/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, after w3c/epub-specs#3128
- Issue: [#726](https://github.com/veripublica/epub-test-books/issues/726)
- Other clauses: none

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The package has one meta with the property pageBreakSource and the value none, but the book has no page list and no page break markers. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. EPUB 3.4 allows zero or one pageBreakSource, and does not tie it to a page list.

## Question

The package has a `pageBreakSource` meta, but the book has no page list and no page break markers. Does a validator accept the book?

## Clause

EPUB 3.4, [`sec-pageBreakSource`](https://www.w3.org/TR/epub-34/#sec-pageBreakSource) (D.2.9 pageBreakSource; Candidate Recommendation Draft, 1 December 2026):

> Cardinality: zero or one

## Expected result

Valid. The cardinality of `pageBreakSource` is "zero or one", and nothing in its definition forbids it in a book with no page list. Here it says nothing useful, but it breaks no rule.

The Candidate Recommendation Draft of 25 November 2026 still said "Exactly one when the publication includes a page list and/or page break markers, otherwise 0." [w3c/epub-specs#3128](https://github.com/w3c/epub-specs/issues/3128) asked whether that was meant as a requirement; the Working Group changed it to "zero or one".

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i page-break-source-no-page-list.epub -u --advisory` | no findings; VALID | `page-break-source-no-page-list.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-break-source-no-page-list.epub -u` | no findings; VALID | `page-break-source-no-page-list.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<meta property="pageBreakSource">none</meta>` in the package metadata.

## History

- 2026-12-02: First version.
