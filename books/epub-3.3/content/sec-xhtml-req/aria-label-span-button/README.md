# `aria-label` on a `span` with the role `button` (valid)

- Book: `aria-label-span-button.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-span-button/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1281](https://github.com/veripublica/epub-test-books/issues/1281)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-naming`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a span has role="button", tabindex and aria-label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role button can have a name from the author. This is the near miss of aria-label-span.

## Question

In `content.xhtml`, a `span` has `role="button"`, `tabindex` and `aria-label`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-naming`](https://www.w3.org/TR/html-aria/#docconformance-naming):

> Authors MAY use aria-label and aria-labelledby attributes to specify accessible names for elements which have an implicit or explicit ARIA role which allows naming from authors.

## Expected result

Valid. The role `button` can have a name from the author. This is the near miss of `aria-label-span`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-span-button.epub -u --advisory` | no findings; VALID | `aria-label-span-button.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-span-button.epub -u` | no findings; VALID | `aria-label-span-button.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><span role="button" tabindex="0" aria-label="More text">More</span></p>`.

## History

- 2027-01-01: First version.
