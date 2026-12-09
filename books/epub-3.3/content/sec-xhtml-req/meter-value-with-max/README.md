# A `meter` whose value is within `max` (valid)

- Book: `meter-value-with-max.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/meter-value-with-max/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#782](https://github.com/veripublica/epub-test-books/issues/782)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a meter has value="5" and max="10". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. 5 is between 0 and 10. This is the valid twin of meter-value-above-maximum.

## Question

In `content.xhtml`, a `meter` has `value="5"` and `max="10"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-meter-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-meter-element) (4.10.14 The meter element; checked 2026-12-03):

> The following inequalities must hold, as applicable:

> minimum ≤ value ≤ maximum

## Expected result

Valid. 5 is between 0 and 10. This is the valid twin of `meter-value-above-maximum`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i meter-value-with-max.epub -u --advisory` | no findings; VALID | `meter-value-with-max.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck meter-value-with-max.epub -u` | no findings; VALID | `meter-value-with-max.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><meter value="5" max="10">5 of 10</meter></p>`.

## History

- 2026-12-03: First version.
