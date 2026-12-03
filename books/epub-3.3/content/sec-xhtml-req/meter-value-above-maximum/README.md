# A `meter` whose value is above its maximum

- Book: `meter-value-above-maximum.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/meter-value-above-maximum/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#781](https://github.com/veripublica/epub-test-books/issues/781)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a meter has value="5" and no max. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. With no max, the maximum is 1.

## Question

In `content.xhtml`, a `meter` has `value="5"` and no `max`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-meter-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-meter-element) (4.10.14 The meter element; checked 2026-12-03):

> The following inequalities must hold, as applicable:

> minimum ≤ value ≤ maximum

> If the max attribute is specified, then let maximum be that attribute's value; otherwise, let it be 1.0.

## Expected result

Invalid. With no `max`, the maximum is 1.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i meter-value-above-maximum.epub -u --advisory` | ERROR RSC-005; INVALID | `meter-value-above-maximum.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck meter-value-above-maximum.epub -u` | no findings; VALID | `meter-value-above-maximum.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><meter value="5">5</meter></p>`.

## History

- 2026-12-03: First version.
