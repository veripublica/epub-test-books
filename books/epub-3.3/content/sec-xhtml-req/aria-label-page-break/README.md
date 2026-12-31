# `aria-label` on a page break marker with the role `doc-pagebreak` (valid)

- Book: `aria-label-page-break.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-page-break/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1283](https://github.com/veripublica/epub-test-books/issues/1283)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-naming`, Digital Publishing WAI-ARIA Module 1.1 `doc-pagebreak`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a page break marker is a span with epub:type="pagebreak", role="doc-pagebreak" and aria-label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role doc-pagebreak can have a name from the author, and the specification of the role has an example with aria-label. This is the near miss of aria-label-page-break-no-role.

## Question

In `content.xhtml`, a page break marker is a `span` with `epub:type="pagebreak"`, `role="doc-pagebreak"` and `aria-label`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-naming`](https://www.w3.org/TR/html-aria/#docconformance-naming):

> Authors MUST NOT specify aria-label or aria-labelledby on elements with implicit WAI-ARIA roles which cannot be named.

Digital Publishing WAI-ARIA Module 1.1, [`doc-pagebreak`](https://www.w3.org/TR/dpub-aria-1.1/#doc-pagebreak):

> <hr id="pg04" role="doc-pagebreak" aria-label="4"/>

## Expected result

Valid. The role `doc-pagebreak` can have a name from the author, and the specification of the role has an example with `aria-label`. This is the near miss of `aria-label-page-break-no-role`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-page-break.epub -u --advisory` | no findings; VALID | `aria-label-page-break.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-page-break.epub -u` | no findings; VALID | `aria-label-page-break.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` gets a paragraph that starts with `<span epub:type="pagebreak" role="doc-pagebreak" id="page1" aria-label="1"/>`, and `nav.xhtml` a page list that links it. The accessibility metadata names the page break marker and the page list.

## History

- 2027-01-01: First version.
