# A `body` in inline SVG `foreignObject`

- Book: `foreignobject-body-inline.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-svg-restrictions/foreignobject-body-inline/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the content documents section
- Issue: [#162](https://github.com/veripublica/epub-test-books/issues/162)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Inline SVG has a foreignObject holding a body. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. `body` is not permitted in SVG embedded by inclusion.

## Question

Inline SVG has a `foreignObject` holding a `body`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-svg-restrictions`](https://www.w3.org/TR/epub-33/#sec-svg-restrictions):

> The [svg] foreignObject element: MUST contain either [html] flow content or exactly one [html] body element.

EPUB 3.3, [`sec-svg-restrictions`](https://www.w3.org/TR/epub-33/#sec-svg-restrictions), a note, which is not normative:

> In the case of SVGs embedded by inclusion, a body element is not permitted per the restrictions on SVG defined in [html].

HTML Living Standard, [`svg-0`](https://html.spec.whatwg.org/multipage/embedded-content-other.html#svg-0) (4.8.16 SVG; checked 2026-12-19):

> When the SVG foreignObject element contains elements from the HTML namespace, such elements must all be flow content.

## Expected result

Invalid. `body` is not permitted in SVG embedded by inclusion.

The EPUB bullet allows a `body`, but an XHTML content document must also meet HTML (`sec-xhtml-req`). In an HTML document the SVG is embedded by inclusion, and HTML allows only flow content in its `foreignObject`. `body` is not flow content.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i foreignobject-body-inline.epub -u --advisory` | ERROR RSC-005; INVALID | `foreignobject-body-inline.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck foreignobject-body-inline.epub -u` | ERROR RSC-005; INVALID | `foreignobject-body-inline.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, inline SVG with a `foreignObject` holding a `body` is added, and the manifest item gets the `svg` property.

## History

- 2026-11-09: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
