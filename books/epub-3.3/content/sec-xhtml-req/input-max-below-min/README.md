# A number `input` whose `max` is below its `min`

- Book: `input-max-below-min.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-max-below-min/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#778](https://github.com/veripublica/epub-test-books/issues/778)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type number has min="10" and max="5". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 5 is less than 10, and numbers have no periodic domain.

## Question

In `content.xhtml`, an `input` of type `number` has `min="10"` and `max="5"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-min-and-max-attributes`](https://html.spec.whatwg.org/multipage/input.html#the-min-and-max-attributes) (4.10.5.3.7 The min and max attributes; checked 2026-12-03):

> If the element does not have a periodic domain, the max attribute's value (the maximum) must not be less than the min attribute's value (its minimum).

## Expected result

Invalid. 5 is less than 10, and numbers have no periodic domain.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-max-below-min.epub -u --advisory` | ERROR RSC-005; INVALID | `input-max-below-min.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-max-below-min.epub -u` | no findings; VALID | `input-max-below-min.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="number" min="10" max="5" aria-label="Number"/></p>`.

## History

- 2026-12-03: First version.
