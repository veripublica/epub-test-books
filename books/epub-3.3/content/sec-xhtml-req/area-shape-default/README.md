# An `area` with `shape="default"` and no `coords` (valid)

- Book: `area-shape-default.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/area-shape-default/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#845](https://github.com/veripublica/epub-test-books/issues/845)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an area has shape="default" and no coords. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The default shape is the whole image, and it must not have coords. This is the valid twin of area-no-shape-no-coords.

## Question

In `content.xhtml`, an `area` has `shape="default"` and no `coords`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-area-element`](https://html.spec.whatwg.org/multipage/image-maps.html#the-area-element) (4.8.13 The area element; checked 2026-12-03):

> In the default state, area elements must not have a coords attribute.

## Expected result

Valid. The default shape is the whole image, and it must not have `coords`. This is the valid twin of `area-no-shape-no-coords`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i area-shape-default.epub -u --advisory` | no findings; VALID | `area-shape-default.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck area-shape-default.epub -u` | no findings; VALID | `area-shape-default.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG with an image map that holds `<area shape="default" href="about.xhtml" alt="About this book"/>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
