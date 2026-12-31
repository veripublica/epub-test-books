# A page list that links every page break marker

- Book: `page-list-all-page-breaks.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/page-list-all-page-breaks/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1184](https://github.com/veripublica/epub-test-books/issues/1184)
- Other clauses: EPUB Accessibility 1.1 `sec-page-src`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has page break markers for pages 1 and 2, and the page list links both. The metadata names no source of the pagination. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. Every marker is in the page list. The pages exist only in this book, and such a book must not name a source. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has page break markers for pages 1 and 2, and the page list links both. The metadata names no source of the pagination. Does an accessibility check accept the book?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> An EPUB publication MUST include a page list.

> EPUB creators MUST include links to all page break markers in the content.

EPUB Accessibility 1.1, [`sec-page-src`](https://www.w3.org/TR/epub-a11y-11/#sec-page-src):

> If EPUB creators insert pagination as a navigation aid for digital-only publications, they must not specify a source (i.e., do not identify the current publication as the source of its own pagination).

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. Every marker is in the page list. The pages exist only in this book, and such a book must not name a source. The book is a valid EPUB.

Whether a book has a print edition is a question for a person, so a check cannot call the missing source a fault.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i page-list-all-page-breaks.epub -u --advisory` | no findings; VALID | `page-list-all-page-breaks.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-list-all-page-breaks.epub -u` | no findings; VALID | `page-list-all-page-breaks.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i page-list-all-page-breaks.epub -u --advisory --accessibility` | no finding | `page-list-all-page-breaks.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets two page break markers, and `nav.xhtml` a `page-list` with a link to each. The accessibility metadata names the markers and the page list.

## History

- 2026-12-31: First version.
