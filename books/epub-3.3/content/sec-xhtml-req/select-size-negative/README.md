# A `select` whose `size` is a negative number

- Book: `select-size-negative.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-size-negative/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#790](https://github.com/veripublica/epub-test-books/issues/790)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has size="-1". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A valid non-negative integer has digits only, so -1 is none.

## Question

In `content.xhtml`, a `select` has `size="-1"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> The size attribute, if specified, must have a value that is a valid non-negative integer greater than zero.

HTML Living Standard, [`non-negative-integers`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#non-negative-integers) (2.3.4.2 Non-negative integers; checked 2026-12-03):

> A string is a valid non-negative integer if it consists of one or more ASCII digits.

## Expected result

Invalid. A valid non-negative integer has digits only, so `-1` is none.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i select-size-negative.epub -u --advisory` | ERROR RSC-005; INVALID | `select-size-negative.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-size-negative.epub -u` | ERROR RSC-005; INVALID | `select-size-negative.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select size="-1" aria-label="Color"><option>Red</option><option>Blue</option></select></p>`.

## History

- 2026-12-03: First version.
