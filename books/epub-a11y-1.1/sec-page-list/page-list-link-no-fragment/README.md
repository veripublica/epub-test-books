# A page list link to a document, with the marker at its start

- Book: `page-list-link-no-fragment.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/page-list-link-no-fragment/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, to write its rules for page navigation and image names
- Issue: [#1200](https://github.com/veripublica/epub-test-books/issues/1200)
- Other clauses: EPUB Accessibility 1.1 `sec-page-nav-applicability`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The marker of page 1 stands before everything else in `content.xhtml`, and the page list links page 1 with `content.xhtml`, without the `id` of the marker. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports no certain fault. The link goes to the start of the document, and the marker is there, so a reader who follows it arrives at page 1. The book is a valid EPUB.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The marker of page 1 stands before everything else in `content.xhtml`, and the page list links page 1 with `content.xhtml`, without the `id` of the marker. Does an accessibility check leave the link alone?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> EPUB creators MUST include links to all page break markers in the content.

EPUB Accessibility 1.1, [`sec-page-nav-applicability`](https://www.w3.org/TR/epub-a11y-11/#sec-page-nav-applicability):

> When EPUB creators include page navigation, the objectives defined in this section apply to the EPUB publication.

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports no certain fault. The link goes to the start of the document, and the marker is there, so a reader who follows it arrives at page 1. The book is a valid EPUB.

The clause asks for links to the markers and does not say how. A check can put it to a person as a question, which is not a finding.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i page-list-link-no-fragment.epub -u --advisory` | no findings; VALID | `page-list-link-no-fragment.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-list-link-no-fragment.epub -u` | no findings; VALID | `page-list-link-no-fragment.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i page-list-link-no-fragment.epub -u --advisory --accessibility` | no finding | `page-list-link-no-fragment.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets page break markers for pages 1 and 2. The first stands directly in `body`, before the `section`. The `page-list` in `nav.xhtml` links page 1 with `content.xhtml` and page 2 with `content.xhtml#page2`. The accessibility metadata names the markers and the page list.

## History

- 2026-12-31: First version.
