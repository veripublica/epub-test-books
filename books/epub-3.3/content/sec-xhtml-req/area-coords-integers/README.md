# An `area` whose `coords` has four integers (valid)

- Book: `area-coords-integers.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/area-coords-integers/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#847](https://github.com/veripublica/epub-test-books/issues/847)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a rectangular area has coords="0,0,5,5". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. There are four integers in the right order. This is the valid twin of area-coords-decimal.

## Question

In `content.xhtml`, a rectangular `area` has `coords="0,0,5,5"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (4.8.13 The area element; checked 2026-12-03):

> In the rectangle state, area elements must have a coords attribute with exactly four integers, the first of which must be less than the third, and the second of which must be less than the fourth.

> The coords attribute must, if specified, contain a valid list of floating-point numbers.

## Expected result

Valid. There are four integers in the right order. This is the valid twin of `area-coords-decimal`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i area-coords-integers.epub -u --advisory` | no findings; VALID | `area-coords-integers.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-coords-integers.epub -u` | no findings; VALID | `area-coords-integers.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG with an image map that holds `<area shape="rect" coords="0,0,5,5" href="about.xhtml" alt="About this book"/>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
