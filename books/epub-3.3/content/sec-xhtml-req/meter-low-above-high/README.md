# A `meter` whose `low` is above its `high`

- Book: `meter-low-above-high.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/meter-low-above-high/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1016
- Issue: [#1016](https://github.com/veripublica/epub-test-books/issues/1016)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml holds \<p>\<meter value="0.5" low="0.8" high="0.2">Half\</meter>\</p>. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. low is 0.8 and high is 0.2. With no min or max the range is 0 to 1, and value, low and high each lie inside it, so the only inequality that fails is low ≤ high. No meter set in the library has low or high; meter-value-above-maximum checks value against the range.

## Question

`content.xhtml` holds `<p><meter value="0.5" low="0.8" high="0.2">Half</meter></p>`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-meter-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-meter-element) (4.10.14 The meter element):

> The following inequalities must hold, as applicable:

> low ≤ high (if both low and high are specified)

## Expected result

Invalid. `low` is 0.8 and `high` is 0.2. With no `min` or `max` the range is 0 to 1, and `value`, `low` and `high` each lie inside it, so the only inequality that fails is `low ≤ high`. No `meter` set in the library has `low` or `high`; `meter-value-above-maximum` checks `value` against the range.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i meter-low-above-high.epub -u --advisory` | ERROR RSC-005; INVALID | `meter-low-above-high.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck meter-low-above-high.epub -u` | no findings; VALID | `meter-low-above-high.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><meter value="0.5" low="0.8" high="0.2">Half</meter></p>`.

## History

- 2026-12-19: First version.
