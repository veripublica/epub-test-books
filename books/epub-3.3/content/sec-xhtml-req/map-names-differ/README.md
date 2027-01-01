# Two `map` elements with different names (valid)

- Book: `map-names-differ.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/map-names-differ/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1303](https://github.com/veripublica/epub-test-books/issues/1303)
- Other clauses: HTML Living Standard `the-map-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, two map elements have the names map-1 and map-2, and an img uses each. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The names differ. This is the near miss of map-name-twice.

## Question

In `content.xhtml`, two `map` elements have the names `map-1` and `map-2`, and an `img` uses each. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-map-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-map-element) (checked 2027-01-01):

> The value of the name attribute must not be equal to the value of the name attribute of another map element in the same tree.

## Expected result

Valid. The names differ. This is the near miss of `map-name-twice`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i map-names-differ.epub -u --advisory` | no findings; VALID | `map-names-differ.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck map-names-differ.epub -u` | no findings; VALID | `map-names-differ.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." usemap="#map-1"/></p><map name="map-1"><area shape="default" href="about.xhtml" alt="About this book"/></map><p><img src="image.jpg" alt="A small gray square." usemap="#map-2"/></p><map name="map-2"><area shape="default" href="content.xhtml" alt="This document"/></map>`. The image is a generated gray JPEG.

## History

- 2027-01-01: First version.
