# Page break markers and no page list

- Book: `page-breaks-no-page-list.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/page-breaks-no-page-list/build.py`
- Origin: built here
- Expected: valid
- Accessibility: sec-page-list
- Accessibility marks: epubveri: missed
- Marks: none
- Asked for by: the maintainer, to start the accessibility sets
- Issue: [#1183](https://github.com/veripublica/epub-test-books/issues/1183)
- Other clauses: EPUB Accessibility 1.1 `sec-page-nav-applicability`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

`content.xhtml` has page break markers for pages 1 and 2, and the navigation document has no page list. Everything else is the EPUB 3 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, a finding for the missing page list expected. A publication with page navigation must include a page list, so an accessibility check reports that there is none. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

`content.xhtml` has page break markers for pages 1 and 2, and the navigation document has no page list. Does an accessibility check report that the page list is missing?

## Clause

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> An EPUB publication MUST include a page list.

> EPUB creators MUST include links to all page break markers in the content.

EPUB Accessibility 1.1, [`sec-page-nav-applicability`](https://www.w3.org/TR/epub-a11y-11/#sec-page-nav-applicability):

> When EPUB creators include page navigation, the objectives defined in this section apply to the EPUB publication.

## Expected result

**EPUB: valid. Accessibility: a finding for the missing page list expected.** A publication with page navigation must include a page list, so an accessibility check reports that there is none. The book is still a valid EPUB: EPUB 3.3 only says SHOULD about EPUB Accessibility.

We read the markers as page navigation: the section describes them as one of its parts. epubveri has no rule for page navigation yet, so the finding is named by its clause and not by an id.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i page-breaks-no-page-list.epub -u --advisory` | no findings; VALID | `page-breaks-no-page-list.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck page-breaks-no-page-list.epub -u` | no findings; VALID | `page-breaks-no-page-list.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i page-breaks-no-page-list.epub -u --advisory --accessibility` | no finding | `page-breaks-no-page-list.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result.

- **epubveri, accessibility: missed.** It has no rule for page navigation yet.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets two paragraphs, each with a `span` that has `epub:type="pagebreak"` and `role="doc-pagebreak"`. The accessibility metadata names the markers.

## History

- 2026-12-31: First version.
