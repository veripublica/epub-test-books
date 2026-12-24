# A `srcset` with a width, and `sizes` (valid)

- Book: `srcset-width-sizes.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-width-sizes/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#853](https://github.com/veripublica/epub-test-books/issues/853)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w" and sizes="50vw". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. sizes is there, and the image is 8 pixels wide. This is the valid twin of srcset-width-no-sizes.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w"` and `sizes="50vw"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-img-element`](https://html.spec.whatwg.org/multipage/embedded-content.html#the-img-element) (4.8.3 The img element; checked 2026-12-03):

> If the srcset attribute is present and has any image candidate strings using a width descriptor, the sizes attribute must also be present.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-03):

> The specified width in an image candidate string's width descriptor must match the natural width in the resource given by the image candidate string's URL, if it has a natural width.

## Expected result

Valid. `sizes` is there, and the image is 8 pixels wide. This is the valid twin of `srcset-width-no-sizes`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i srcset-width-sizes.epub -u --advisory` | no findings; VALID | `srcset-width-sizes.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-width-sizes.epub -u` | no findings; VALID | `srcset-width-sizes.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg 8w" sizes="50vw"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
