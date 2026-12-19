# A `srcset` with a width and no `sizes`

- Book: `srcset-width-no-sizes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-width-no-sizes/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#852](https://github.com/veripublica/epub-test-books/issues/852)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w" and no sizes. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 8w is a width descriptor, so sizes is required.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w"` and no `sizes`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-img-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element) (4.8.3 The img element; checked 2026-12-03):

> If the srcset attribute is present and has any image candidate strings using a width descriptor, the sizes attribute must also be present.

## Expected result

Invalid. `8w` is a width descriptor, so `sizes` is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i srcset-width-no-sizes.epub -u --advisory` | ERROR RSC-005; INVALID | `srcset-width-no-sizes.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-width-no-sizes.epub -u` | no findings; VALID | `srcset-width-no-sizes.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg 8w"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
