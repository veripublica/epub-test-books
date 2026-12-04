# An `input` whose `maxlength` is not a number

- Book: `input-maxlength-not-number.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-maxlength-not-number/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#773](https://github.com/veripublica/epub-test-books/issues/773)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input has maxlength="x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. x is not a string of digits.

## Question

In `content.xhtml`, an `input` has `maxlength="x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`limiting-user-input-length:-the-maxlength-attribute`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#limiting-user-input-length:-the-maxlength-attribute) (4.10.19.3 Limiting user input length: the maxlength attribute; checked 2026-12-03):

> If an element has its form control maxlength attribute specified, the attribute's value must be a valid non-negative integer.

HTML Living Standard, [`non-negative-integers`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#non-negative-integers) (2.3.4.2 Non-negative integers; checked 2026-12-03):

> A string is a valid non-negative integer if it consists of one or more ASCII digits.

## Expected result

Invalid. `x` is not a string of digits.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-maxlength-not-number.epub -u --advisory` | ERROR RSC-005; INVALID | `input-maxlength-not-number.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-maxlength-not-number.epub -u` | ERROR RSC-005; INVALID | `input-maxlength-not-number.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" maxlength="x" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
