# An `ol` with a `type` HTML does not define

- Book: `ol-type-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/ol-type-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#835](https://github.com/veripublica/epub-test-books/issues/835)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an ol has type="x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The table has 1, a, A, i and I.

## Question

In `content.xhtml`, an `ol` has `type="x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-ol-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-ol-element) (4.4.5 The ol element; checked 2026-12-03):

> The attribute, if specified, must have a value that is identical to one of the characters given in the first cell of one of the rows of the following table.

## Expected result

Invalid. The table has `1`, `a`, `A`, `i` and `I`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i ol-type-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `ol-type-unknown.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck ol-type-unknown.epub -u` | ERROR RSC-005; INVALID | `ol-type-unknown.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ol type="x"><li>One</li></ol>`.

## History

- 2026-12-03: First version.
