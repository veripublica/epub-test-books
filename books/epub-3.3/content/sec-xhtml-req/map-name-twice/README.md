# Two `map` elements with the same `name`

- Book: `map-name-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/map-name-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1302](https://github.com/veripublica/epub-test-books/issues/1302)
- Other clauses: HTML Living Standard `the-map-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, two map elements have name="map". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Two map elements in one document must not have the same name. map-names-differ is the near miss.

## Question

In `content.xhtml`, two `map` elements have `name="map"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-map-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-map-element) (checked 2027-01-01):

> The value of the name attribute must not be equal to the value of the name attribute of another map element in the same tree.

## Expected result

Invalid. Two `map` elements in one document must not have the same name. `map-names-differ` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i map-name-twice.epub -u --advisory` | ERROR RSC-005, ERROR RSC-005; INVALID | `map-name-twice.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck map-name-twice.epub -u` | ERROR RSC-005, ERROR RSC-005; INVALID | `map-name-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." usemap="#map"/></p><map name="map"><area shape="default" href="about.xhtml" alt="About this book"/></map><map name="map"><area shape="default" href="content.xhtml" alt="This document"/></map>`. The image is a generated gray JPEG.

## History

- 2027-01-01: First version.
