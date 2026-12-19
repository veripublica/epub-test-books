# An `area` with neither `shape` nor `coords`

- Book: `area-no-shape-no-coords.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/area-no-shape-no-coords/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#844](https://github.com/veripublica/epub-test-books/issues/844)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an area has href and alt, and neither shape nor coords. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Without shape the area is a rectangle, and a rectangle must have coords.

## Question

In `content.xhtml`, an `area` has `href` and `alt`, and neither `shape` nor `coords`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (4.8.13 The area element; checked 2026-12-03):

> In the rectangle state, area elements must have a coords attribute with exactly four integers, the first of which must be less than the third, and the second of which must be less than the fourth.

> The attribute's missing value default and invalid value default are both the rectangle state.

## Expected result

Invalid. Without `shape` the area is a rectangle, and a rectangle must have `coords`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i area-no-shape-no-coords.epub -u --advisory` | ERROR RSC-005; INVALID | `area-no-shape-no-coords.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-no-shape-no-coords.epub -u` | no findings; VALID | `area-no-shape-no-coords.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG with an image map that holds `<area href="about.xhtml" alt="About this book"/>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
