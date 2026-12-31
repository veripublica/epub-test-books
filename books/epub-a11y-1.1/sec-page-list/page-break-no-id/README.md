# A page break marker with no `id`

- Book: `page-break-no-id.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/page-break-no-id/build.py`
- Origin: built here
- Expected: valid
- Accessibility: sec-page-list
- Accessibility marks: epubveri: missed
- Marks: none
- Asked for by: epubveri, to write its rules for page navigation and image names
- Issue: [#1198](https://github.com/veripublica/epub-test-books/issues/1198)
- Other clauses: EPUB Accessibility 1.1 `sec-page-nav-applicability`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The marker of page 2 has no `id`, and the page list links only page 1. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, a finding for the incomplete page list expected. The page list must link all page break markers in the content. No link can name a marker with no `id`, and this one is not at the start of the document, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

The marker of page 2 has no `id`, and the page list links only page 1. Does an accessibility check report that page 2 is left out?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> EPUB creators MUST include links to all page break markers in the content.

EPUB Accessibility 1.1, [`sec-page-nav-applicability`](https://www.w3.org/TR/epub-a11y-11/#sec-page-nav-applicability):

> When EPUB creators include page navigation, the objectives defined in this section apply to the EPUB publication.

## Expected result

**EPUB: valid. Accessibility: a finding for the incomplete page list expected.** The page list must link all page break markers in the content. No link can name a marker with no `id`, and this one is not at the start of the document, so an accessibility check reports it. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

`page-break-not-in-page-list` has the same fault, with a marker that could be linked. A check that collects markers by their `id` would miss this one. epubveri has no rule for page navigation yet, so the finding is named by its clause and not by an id.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i page-break-no-id.epub -u --advisory` | no findings; VALID | `page-break-no-id.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-break-no-id.epub -u` | no findings; VALID | `page-break-no-id.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i page-break-no-id.epub -u --advisory --accessibility` | no finding | `page-break-no-id.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result.

- **epubveri, accessibility: missed.** It has no rule for page navigation yet.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets page break markers for pages 1 and 2. The second has no `id`. The `page-list` in `nav.xhtml` links the first. The accessibility metadata names the markers and the page list.

## History

- 2026-12-31: First version.
