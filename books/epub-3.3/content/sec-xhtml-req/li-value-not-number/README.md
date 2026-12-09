# An `li` whose `value` is not a number

- Book: `li-value-not-number.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/li-value-not-number/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#834](https://github.com/veripublica/epub-test-books/issues/834)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an li of an ol has value="x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. x is not an integer.

## Question

In `content.xhtml`, an `li` of an `ol` has `value="x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-li-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-li-element) (4.4.8 The li element; checked 2026-12-03):

> The value attribute, if present, must be a valid integer.

## Expected result

Invalid. `x` is not an integer.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i li-value-not-number.epub -u --advisory` | ERROR RSC-005; INVALID | `li-value-not-number.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck li-value-not-number.epub -u` | ERROR RSC-005; INVALID | `li-value-not-number.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ol><li value="x">One</li></ol>`.

## History

- 2026-12-03: First version.
