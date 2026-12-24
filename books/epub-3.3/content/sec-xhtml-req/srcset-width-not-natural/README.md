# A `srcset` width that is not the image's width, `16w` on an 8-pixel JPEG

- Book: `srcset-width-not-natural.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-width-not-natural/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #993
- Issue: [#993](https://github.com/veripublica/epub-test-books/issues/993)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 16w" and sizes="50vw". image.jpg is the generated 8×8 gray JPEG. It is srcset-width-sizes with 8w changed to 16w. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The JPEG has a natural width of 8 pixels, and the descriptor says 16. Every existing width descriptor in the library is 8w on an 8-pixel image, so none tests this sentence; a checker has to read the image's width to find it.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 16w"` and `sizes="50vw"`. `image.jpg` is the generated 8×8 gray JPEG. It is `srcset-width-sizes` with `8w` changed to `16w`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-19):

> The specified width in an image candidate string's width descriptor must match the natural width in the resource given by the image candidate string's URL, if it has a natural width.

## Expected result

Invalid. The JPEG has a natural width of 8 pixels, and the descriptor says 16. Every existing width descriptor in the library is `8w` on an 8-pixel image, so none tests this sentence; a checker has to read the image's width to find it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i srcset-width-not-natural.epub -u --advisory` | ERROR RSC-005; INVALID | `srcset-width-not-natural.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-width-not-natural.epub -u` | no findings; VALID | `srcset-width-not-natural.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: RSC-005 is a width descriptor that does not match the image's natural width. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`srcset-width-sizes` with `8w` changed to `16w`. `image.jpg` is the 8×8 gray JPEG from `scripts/lib/minijpeg.py`.

## History

- 2026-12-19: First version.
