# A `srcset` with a descriptor HTML does not define

- Book: `srcset-unknown-descriptor.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-unknown-descriptor/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#848](https://github.com/veripublica/epub-test-books/issues/848)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 5q". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A descriptor ends in w or x, and 5q ends in neither.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 5q"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-03):

> If present, its value must consist of one or more image candidate strings, each separated from the next by a U+002C COMMA character (,).

> A width descriptor, consisting of: ASCII whitespace, a valid non-negative integer giving a number greater than zero representing the width descriptor value, and a U+0077 LATIN SMALL LETTER W character.

> A pixel density descriptor, consisting of: ASCII whitespace, a valid floating-point number giving a number greater than zero representing the pixel density descriptor value, and a U+0078 LATIN SMALL LETTER X character.

## Expected result

Invalid. A descriptor ends in `w` or `x`, and `5q` ends in neither.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i srcset-unknown-descriptor.epub -u --advisory` | ERROR RSC-005; INVALID | `srcset-unknown-descriptor.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-unknown-descriptor.epub -u` | no findings; VALID | `srcset-unknown-descriptor.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg 5q"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
