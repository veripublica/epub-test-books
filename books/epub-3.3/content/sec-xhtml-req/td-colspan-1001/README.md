# A `td` with `colspan="1001"`

- Book: `td-colspan-1001.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/td-colspan-1001/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#841](https://github.com/veripublica/epub-test-books/issues/841)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a td has colspan="1001". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 1001 is more than 1000.

## Question

In `content.xhtml`, a `td` has `colspan="1001"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`attributes-common-to-td-and-th-elements`](https://html.spec.whatwg.org/multipage/tables.html#attributes-common-to-td-and-th-elements) (4.9.11 Attributes common to td and th elements; checked 2026-12-03):

> The td and th elements may have a colspan content attribute specified, whose value must be a valid non-negative integer greater than zero and less than or equal to 1000.

## Expected result

Invalid. 1001 is more than 1000.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i td-colspan-1001.epub -u --advisory` | ERROR RSC-005; INVALID | `td-colspan-1001.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck td-colspan-1001.epub -u` | no findings; VALID | `td-colspan-1001.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<table> <tr><td colspan="1001">1900</td></tr> </table>`.

## History

- 2026-12-03: First version.
