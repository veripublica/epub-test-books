# A `select` whose `size` is 0

- Book: `select-size-zero.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-size-zero/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#789](https://github.com/veripublica/epub-test-books/issues/789)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has size="0". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 0 is not greater than zero.

## Question

In `content.xhtml`, a `select` has `size="0"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> The size attribute, if specified, must have a value that is a valid non-negative integer greater than zero.

HTML Living Standard, [`non-negative-integers`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#non-negative-integers) (2.3.4.2 Non-negative integers; checked 2026-12-03):

> A string is a valid non-negative integer if it consists of one or more ASCII digits.

## Expected result

Invalid. 0 is not greater than zero.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i select-size-zero.epub -u --advisory` | ERROR RSC-005; INVALID | `select-size-zero.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-size-zero.epub -u` | ERROR RSC-005; INVALID | `select-size-zero.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select size="0" aria-label="Color"><option>Red</option><option>Blue</option></select></p>`.

## History

- 2026-12-03: First version.
