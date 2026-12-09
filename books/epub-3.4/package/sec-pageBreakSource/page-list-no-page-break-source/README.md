# A page list with no pageBreakSource (valid)

- Book: `page-list-no-page-break-source.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/package/sec-pageBreakSource/page-list-no-page-break-source/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, after w3c/epub-specs#3128
- Issue: [#725](https://github.com/veripublica/epub-test-books/issues/725)
- Other clauses: none

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The navigation document has a page list with one entry, and the package has no pageBreakSource meta. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. EPUB 3.4 allows zero or one pageBreakSource, so a book with a page list may leave it out.

## Question

The navigation document has a page list, but the package has no `pageBreakSource` meta. Does a validator accept the book?

## Clause

EPUB 3.4, [`sec-pageBreakSource`](https://www.w3.org/TR/epub-34/#sec-pageBreakSource) (D.2.9 pageBreakSource; Candidate Recommendation Draft, 1 December 2026):

> Cardinality: zero or one

## Expected result

Valid. The cardinality of `pageBreakSource` is "zero or one", with or without a page list.

The Candidate Recommendation Draft of 25 November 2026 still said "Exactly one when the publication includes a page list and/or page break markers, otherwise 0." [w3c/epub-specs#3128](https://github.com/w3c/epub-specs/issues/3128) asked whether that was meant as a requirement; the Working Group changed it to "zero or one".

The EPUB 3.3 set `nav/sec-nav-pagelist/page-list` is the same case under EPUB 3.3, where `pageBreakSource` does not exist.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i page-list-no-page-break-source.epub -u --advisory` | no findings; VALID | `page-list-no-page-break-source.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-list-no-page-break-source.epub -u` | no findings; VALID | `page-list-no-page-break-source.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with a `page-list` nav of one entry (`content.xhtml#content`) in `nav.xhtml` (`scripts/lib/navvariants.py`). The package metadata is not changed.

## History

- 2026-12-02: First version.
