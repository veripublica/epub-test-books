# A page break marker that the page list leaves out

- Book: `page-break-not-in-page-list.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/page-break-not-in-page-list/build.py`
- Origin: built here
- Expected: valid
- Accessibility: sec-page-list
- Accessibility marks: epubveri: missed
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1182](https://github.com/veripublica/epub-test-books/issues/1182)
- Other clauses: EPUB Accessibility 1.1 `sec-page-nav-applicability`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has page break markers for pages 1 and 2, and the page list links only page 1. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, a finding for the incomplete page list expected. The page list must link all page break markers in the content, so an accessibility check reports the one it leaves out. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has page break markers for pages 1 and 2, and the page list links only page 1. Does an accessibility check report that page 2 is left out?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> EPUB creators MUST include links to all page break markers in the content.

EPUB Accessibility 1.1, [`sec-page-nav-applicability`](https://www.w3.org/TR/epub-a11y-11/#sec-page-nav-applicability):

> When EPUB creators include page navigation, the objectives defined in this section apply to the EPUB publication.

## Expected result

**EPUB: valid. Accessibility: a finding for the incomplete page list expected.** The page list must link all page break markers in the content, so an accessibility check reports the one it leaves out. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

`page-list-all-page-breaks` is its near miss. epubveri has no rule for page navigation yet, so the finding is named by its clause and not by an id.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i page-break-not-in-page-list.epub -u --advisory` | no findings; VALID | `page-break-not-in-page-list.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-break-not-in-page-list.epub -u` | no findings; VALID | `page-break-not-in-page-list.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i page-break-not-in-page-list.epub -u --advisory --accessibility` | no finding | `page-break-not-in-page-list.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result.

- **epubveri, accessibility: missed.** It has no rule for page navigation yet.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets two page break markers, and `nav.xhtml` a `page-list` with a link to the first. The accessibility metadata names the markers and the page list.

## History

- 2026-12-31: First version.
