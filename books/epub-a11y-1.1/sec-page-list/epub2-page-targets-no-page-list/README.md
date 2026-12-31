# Page targets in an EPUB 2 book with no `pageList`

- Book: `epub2-page-targets-no-page-list.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-a11y-1.1/sec-page-list/epub2-page-targets-no-page-list/build.py`
- Origin: built here
- Expected: valid
- Accessibility: no finding
- Marks: none
- Asked for by: epubveri, to write its rules for page navigation and image names
- Issue: [#1197](https://github.com/veripublica/epub-test-books/issues/1197)
- Other clauses: EPUB Accessibility 1.1 `sec-page-list`, EPUB Accessibility 1.1 `sec-application`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

An EPUB 2 book has a `span` with `id="page1"` and one with `id="page2"`, and no `pageList` in the NCX. Everything else is the EPUB 2 template, which raises no finding.

Expected result: valid as an EPUB. For accessibility, no finding expected. An accessibility check reports no certain fault. EPUB 2 has no markup that says that an element is a page break, and a name such as `page1` proves nothing. The book is a valid EPUB 2 publication.

A book with no finding has not been shown to be accessible. Most of WCAG needs a person to check it.

## Question

An EPUB 2 book has a `span` with `id="page1"` and one with `id="page2"`, and no `pageList` in the NCX. Does an accessibility check keep from guessing that they are page break markers?

## Clause

EPUB Accessibility Techniques 1.1, [pageBreakMarkers](https://www.w3.org/TR/epub-a11y-tech-11/#pageBreakMarkers):

> EPUB 2 does not include markup to identify static page break marks in the content. Page break destinations can be included to enable hyperlinking, but the page list is the only way a user can jump to the locations.

EPUB Accessibility 1.1, [`sec-page-list`](https://www.w3.org/TR/epub-a11y-11/#sec-page-list):

> An EPUB publication MUST include a page list.

EPUB Accessibility 1.1, [`sec-application`](https://www.w3.org/TR/epub-a11y-11/#sec-application):

> This specification is applicable to any EPUB publication, even if the content conforms to an older version of EPUB that does not refer to this specification (e.g., EPUB 2 [opf-201]).

## Expected result

**EPUB: valid. Accessibility: no finding expected.** An accessibility check reports no certain fault. EPUB 2 has no markup that says that an element is a page break, and a name such as `page1` proves nothing. The book is a valid EPUB 2 publication.

A person who knows that these are page breaks would ask for the `pageList`. A check can put that to a person as a question, which is not a finding. This is the near miss of `page-breaks-no-page-list`.

"No finding" does not mean that the book conforms to EPUB Accessibility or WCAG.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i epub2-page-targets-no-page-list.epub -u --advisory` | no findings; VALID | `epub2-page-targets-no-page-list.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck epub2-page-targets-no-page-list.epub -u` | no findings; VALID | `epub2-page-targets-no-page-list.epubcheck-5.4.0.txt` |
| epubveri 0.63.0, accessibility | `epubveri -i epub2-page-targets-no-page-list.epub -u --advisory --accessibility` | no finding | `epub2-page-targets-no-page-list.accessibility-epubveri-0.63.0.txt` |

Both agree with the expected EPUB result, and epubveri with the expected accessibility result, so there is nothing to mark.

epubcheck has no accessibility report.

## Build

`content.xhtml` gets two paragraphs that start with `<span id="page1"></span>` and `<span id="page2"></span>`. The accessibility metadata names the markers.

## History

- 2026-12-31: First version.
