# An EPUB 2 book with a `pageList` in the NCX

- Book: `epub2-page-list.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/epub2-page-list/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, to write its rules for page navigation and image names
- Issue: [#1196](https://github.com/veripublica/epub-test-books/issues/1196)
- Other clauses: EPUB Accessibility Techniques 1.1 `pageList`, EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book has a `span` with an `id` at the start of pages 1 and 2, and a `pageList` in the NCX that links both. Everything else is the EPUB 2 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports nothing. The `pageList` of the NCX is the page list of an EPUB 2 book. The book is a valid EPUB 2 publication.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book has a `span` with an `id` at the start of pages 1 and 2, and a `pageList` in the NCX that links both. Does an accessibility check accept the page list?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> An EPUB publication MUST include a page list.

EPUB Accessibility Techniques 1.1, [pageList](https://www.w3.org/TR/epub-a11y-tech-11/#pageList):

> The EPUB navigation document allows the inclusion of a page-list nav [epub-3], while the EPUB 2 NCX file provides the same functionality through the pageList element [opf-201].

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports nothing. The `pageList` of the NCX is the page list of an EPUB 2 book. The book is a valid EPUB 2 publication.

The pages exist only in this book, so the metadata names no source of the pagination.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-page-list.epub -u --advisory` | no findings; VALID | `epub2-page-list.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-page-list.epub -u` | no findings; VALID | `epub2-page-list.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-page-list.epub -u --advisory --accessibility` | no finding | `epub2-page-list.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets two paragraphs that start with `<span id="page1"></span>` and `<span id="page2"></span>`, and `toc.ncx` a `pageList` with two `pageTarget` elements. The accessibility metadata names the markers and the page list.

## History

- 2026-12-31: First version.
