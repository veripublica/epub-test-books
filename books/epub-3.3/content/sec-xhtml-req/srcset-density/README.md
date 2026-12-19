# A `srcset` with two candidates of different densities (valid)

- Book: `srcset-density.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-density/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#851](https://github.com/veripublica/epub-test-books/issues/851)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg, image-2.jpg 2x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The densities are 1 and 2. This is the valid twin of srcset-same-density.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg, image-2.jpg 2x"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-03):

> There must not be an image candidate string for an element that has the same pixel density descriptor value as another image candidate string's pixel density descriptor value for the same element. For the purpose of this requirement, an image candidate string with no descriptors is equivalent to an image candidate string with a 1x descriptor.

## Expected result

Valid. The densities are 1 and 2. This is the valid twin of `srcset-same-density`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i srcset-density.epub -u --advisory` | no findings; VALID | `srcset-density.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-density.epub -u` | no findings; VALID | `srcset-density.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg, image-2.jpg 2x"/>`. `image.jpg` and `image-2.jpg` are generated 8×8 gray JPEGs in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
