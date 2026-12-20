# A `picture` without `img`

- Book: `picture-no-img.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/picture-no-img/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#876](https://github.com/veripublica/epub-test-books/issues/876)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a picture holds a source and no img. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. One img is required. The source elements only offer it other files.

## Question

In `content.xhtml`, a `picture` holds a `source` and no `img`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-picture-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-picture-element) (4.8.1 The picture element; checked 2026-12-03):

> Zero or more source elements, followed by one img element, optionally intermixed with script-supporting elements.

## Expected result

Invalid. One `img` is required. The `source` elements only offer it other files.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i picture-no-img.epub -u --advisory` | ERROR RSC-005; INVALID | `picture-no-img.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck picture-no-img.epub -u` | ERROR RSC-005; INVALID | `picture-no-img.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<picture><source srcset="image.jpg" type="image/jpeg"/></picture>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest. The accessibility metadata says the book has an image without a text alternative, and does not list `alternativeText` among its features.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
- 2026-12-19: The accessibility metadata no longer lists `alternativeText`, and the summary says the image has no text alternative; the book has none (#989, reported by paskal).
