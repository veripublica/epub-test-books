# A `meter` whose value has an exponent (valid)

- Book: `meter-value-exponent.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/meter-value-exponent/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#770](https://github.com/veripublica/epub-test-books/issues/770)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a meter has value="1e-1". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A valid floating-point number may end in e and an exponent. 1e-1 is 0.1, which is within the range of 0 to 1.

## Question

In `content.xhtml`, a `meter` has `value="1e-1"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-meter-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-meter-element) (4.10.14 The meter element; checked 2026-12-03):

> The value, min, low, high, max, and optimum attributes, when present, must have values that are valid floating-point numbers.

HTML Living Standard, [`floating-point-numbers`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#floating-point-numbers) (2.3.4.3 Floating-point numbers; checked 2026-12-03):

> Either a U+0065 LATIN SMALL LETTER E character (e) or a U+0045 LATIN CAPITAL LETTER E character (E).

## Expected result

Valid. A valid floating-point number may end in `e` and an exponent. `1e-1` is 0.1, which is within the range of 0 to 1.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i meter-value-exponent.epub -u --advisory` | no findings; VALID | `meter-value-exponent.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck meter-value-exponent.epub -u` | no findings; VALID | `meter-value-exponent.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><meter value="1e-1">0.1</meter></p>`.

## History

- 2026-12-03: First version.
