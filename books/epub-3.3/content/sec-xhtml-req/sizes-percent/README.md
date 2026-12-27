# A `sizes` with a percentage

- Book: `sizes-percent.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/sizes-percent/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#855](https://github.com/veripublica/epub-test-books/issues/855)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg 8w" and sizes="50%". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A source size value is a length, and a percentage is not allowed.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg 8w"` and `sizes="50%"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`sizes-attributes`](https://html.spec.whatwg.org/multipage/images.html#sizes-attributes) (4.8.4.2.2 Sizes attributes; checked 2026-12-03):

> If present, the value must be a valid source size list.

> Percentages are not allowed in a `<source-size-value>`, to avoid confusion about what it would be relative to.

## Expected result

Invalid. A source size value is a length, and a percentage is not allowed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i sizes-percent.epub -u --advisory` | ERROR RSC-005; INVALID | `sizes-percent.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck sizes-percent.epub -u` | no findings; VALID | `sizes-percent.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg 8w" sizes="50%"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
