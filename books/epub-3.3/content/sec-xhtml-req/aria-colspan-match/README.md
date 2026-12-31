# `aria-colspan` that matches `colspan` (valid)

- Book: `aria-colspan-match.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-colspan-match/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1293](https://github.com/veripublica/epub-test-books/issues/1293)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-attr`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a td has colspan="2" and aria-colspan="2". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. With the same value the pair is a SHOULD NOT, so a warning would fit and an error would not. This is the near miss of aria-colspan-mismatch.

## Question

In `content.xhtml`, a `td` has `colspan="2"` and `aria-colspan="2"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-attr`](https://www.w3.org/TR/html-aria/#docconformance-attr):

> Authors SHOULD NOT use the aria-colspan attribute on any element which also has a colspan attribute.

> Authors MUST NOT use aria-colspan on any element which also has a colspan attribute, and the values of each attribute do not match.

## Expected result

Valid. With the same value the pair is a SHOULD NOT, so a warning would fit and an error would not. This is the near miss of `aria-colspan-mismatch`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-colspan-match.epub -u --advisory` | no findings; VALID | `aria-colspan-match.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-colspan-match.epub -u` | no findings; VALID | `aria-colspan-match.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<table><tr><th>Year</th><th>Month</th></tr><tr><td colspan="2" aria-colspan="2">2026</td></tr></table>`.

## History

- 2027-01-01: First version.
