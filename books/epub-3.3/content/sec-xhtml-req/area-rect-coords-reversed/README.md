# A rectangle `area` whose first coordinate is greater than its third

- Book: `area-rect-coords-reversed.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/area-rect-coords-reversed/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1003
- Issue: [#1003](https://github.com/veripublica/epub-test-books/issues/1003)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a generated gray JPEG with an image map that holds \<area shape="rect" coords="5,0,0,5" href="about.xhtml" alt="About this book"/>. The book is area-coords-integers with the first and third numbers swapped. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The first number, 5, is not less than the third, 0. The second, 0, is less than the fourth, 5, so only the first pair is out of order. The image map processing model swaps such numbers (4.8.14.2 image-map-processing-model, step 5), so the area gets the same clickable region as in area-coords-integers.

## Question

`content.xhtml` shows a generated gray JPEG with an image map that holds `<area shape="rect" coords="5,0,0,5" href="about.xhtml" alt="About this book"/>`. The book is `area-coords-integers` with the first and third numbers swapped. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (4.8.13 The area element):

> In the rectangle state, area elements must have a coords attribute with exactly four integers, the first of which must be less than the third, and the second of which must be less than the fourth.

## Expected result

Invalid. The first number, 5, is not less than the third, 0. The second, 0, is less than the fourth, 5, so only the first pair is out of order. The image map processing model swaps such numbers (4.8.14.2 [`image-map-processing-model`](https://html.spec.whatwg.org/multipage/image-maps.html#image-map-processing-model), step 5), so the area gets the same clickable region as in `area-coords-integers`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i area-rect-coords-reversed.epub -u --advisory` | ERROR RSC-005; INVALID | `area-rect-coords-reversed.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-rect-coords-reversed.epub -u` | no findings; VALID | `area-rect-coords-reversed.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`area-coords-integers` with `coords="0,0,5,5"` changed to `coords="5,0,0,5"`.

## History

- 2026-12-19: First version.
