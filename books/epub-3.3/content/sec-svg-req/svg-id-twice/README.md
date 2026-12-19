# An SVG content document with the same `id` twice

- Book: `svg-id-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-svg-req/svg-id-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#901](https://github.com/veripublica/epub-test-books/issues/901)
- Other clauses: SVG 2 `IDAttribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In picture.svg, which is in the spine, two rect elements have the same id. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An id must be unique in the document.

## Question

In `picture.svg`, which is in the spine, two `rect` elements have the same `id`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-svg-req`](https://www.w3.org/TR/epub-33/#sec-svg-req):

> An SVG content document MUST be a conforming SVG stand-alone file [svg] and conform to all content conformance constraints expressed in 6.2.3 Restrictions on SVG.

SVG 2, [`IDAttribute`](https://www.w3.org/TR/SVG2/struct.html#IDAttribute) (5.11.2 Attributes common to all elements: ‘id’; Candidate Recommendation):

> The ‘id’ attribute must be unique within the node tree, must not be an empty string, and must not contain any whitespace characters.

## Expected result

Invalid. An id must be unique in the document.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i svg-id-twice.epub -u --advisory` | ERROR RSC-005, ERROR RSC-005; INVALID | `svg-id-twice.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-id-twice.epub -u` | ERROR RSC-005, ERROR RSC-005; INVALID | `svg-id-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`picture.svg` is in the manifest and the spine. It holds two `rect` elements with `id="a"`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
