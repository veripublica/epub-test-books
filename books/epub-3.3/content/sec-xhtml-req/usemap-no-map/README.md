# An image whose `usemap` names no `map`

- Book: `usemap-no-map.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/usemap-no-map/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1301](https://github.com/veripublica/epub-test-books/issues/1301)
- Other clauses: HTML Living Standard `authoring`, HTML Living Standard `syntax-references`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has usemap="#shapes", and the only map has name="map". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. usemap must name a map in the same document, and no map has the name shapes.

## Question

In `content.xhtml`, an `img` has `usemap="#shapes"`, and the only `map` has `name="map"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`authoring`](https://html.spec.whatwg.org/multipage/image-maps.html#authoring) (checked 2027-01-01):

> The usemap attribute, if specified, must be a valid hash-name reference to a map element.

HTML Living Standard, [`syntax-references`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#syntax-references) (checked 2027-01-01):

> A valid hash-name reference to an element of type type is a string consisting of a U+0023 NUMBER SIGN character (#) followed by a string which exactly matches the value of the name attribute of an element with type type in the same tree.

## Expected result

Invalid. `usemap` must name a `map` in the same document, and no `map` has the name shapes.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i usemap-no-map.epub -u --advisory` | no findings; VALID | `usemap-no-map.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck usemap-no-map.epub -u` | no findings; VALID | `usemap-no-map.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." usemap="#shapes"/></p><map name="map"><area shape="default" href="about.xhtml" alt="About this book"/></map>`. The image is a generated gray JPEG.

## History

- 2027-01-01: First version.
