# A `srcset` with two candidates of the same width

- Book: `srcset-same-width.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-same-width/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1015
- Issue: [#1015](https://github.com/veripublica/epub-test-books/issues/1015)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w, image-2.jpg 8w" and sizes="50vw". image.jpg and image-2.jpg are generated 8×8 gray JPEGs, as in srcset-same-density. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Both candidates have the width descriptor 8. Each image is 8 pixels wide, so each descriptor matches its image, and sizes is present, so this is the only defect. This is the width counterpart of srcset-same-density; HTML states the two rules in separate sentences.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w, image-2.jpg 8w"` and `sizes="50vw"`. `image.jpg` and `image-2.jpg` are generated 8×8 gray JPEGs, as in `srcset-same-density`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-19):

> There must not be an image candidate string for an element that has the same width descriptor value as another image candidate string's width descriptor value for the same element.

## Expected result

Invalid. Both candidates have the width descriptor 8. Each image is 8 pixels wide, so each descriptor matches its image, and `sizes` is present, so this is the only defect. This is the width counterpart of `srcset-same-density`; HTML states the two rules in separate sentences.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i srcset-same-width.epub -u --advisory` | ERROR RSC-005; INVALID | `srcset-same-width.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-same-width.epub -u` | no findings; VALID | `srcset-same-width.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows `<img src="image.jpg" alt="A small gray square." srcset="image.jpg 8w, image-2.jpg 8w" sizes="50vw"/>`. `image.jpg` and `image-2.jpg` are 8×8 gray JPEGs from `scripts/lib/minijpeg.py`, as in `srcset-same-density`.

## History

- 2026-12-19: First version.
