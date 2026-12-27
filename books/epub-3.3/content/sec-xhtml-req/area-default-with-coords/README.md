# An `area` with `shape="default"` and a `coords` attribute

- Book: `area-default-with-coords.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/area-default-with-coords/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1011
- Issue: [#1011](https://github.com/veripublica/epub-test-books/issues/1011)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml shows a generated gray JPEG with an image map that holds \<area shape="default" coords="0,0,5,5" href="about.xhtml" alt="About this book"/>. The book is area-shape-default with the coords of area-coords-integers added. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. shape="default" puts the area in the default state, which must not have coords. The value itself is a valid list of floating-point numbers, so the presence of the attribute is the only defect. area-shape-default (valid) has no coords, and area-no-shape-no-coords tests the opposite rule, a state that needs coords; no area set has an attribute its state forbids.

## Question

`content.xhtml` shows a generated gray JPEG with an image map that holds `<area shape="default" coords="0,0,5,5" href="about.xhtml" alt="About this book"/>`. The book is `area-shape-default` with the `coords` of `area-coords-integers` added. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (4.8.13 The area element):

> In the default state, area elements must not have a coords attribute. (The area is the whole image.)

## Expected result

Invalid. `shape="default"` puts the `area` in the default state, which must not have `coords`. The value itself is a valid list of floating-point numbers, so the presence of the attribute is the only defect. `area-shape-default` (valid) has no `coords`, and `area-no-shape-no-coords` tests the opposite rule, a state that needs `coords`; no `area` set has an attribute its state forbids.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i area-default-with-coords.epub -u --advisory` | ERROR RSC-005; INVALID | `area-default-with-coords.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-default-with-coords.epub -u` | ERROR RSC-005; INVALID | `area-default-with-coords.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`area-shape-default` with `coords="0,0,5,5"`, the value of `area-coords-integers`, added to the `area`.

## History

- 2026-12-19: First version.
