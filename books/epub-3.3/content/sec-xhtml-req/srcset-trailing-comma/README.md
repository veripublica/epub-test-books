# A `srcset` that ends in a comma

- Book: `srcset-trailing-comma.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/srcset-trailing-comma/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#849](https://github.com/veripublica/epub-test-books/issues/849)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img has srcset="image.jpg,". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A comma separates two candidates, and there is no second one. A URL here may not end in a comma either.

## Question

In `content.xhtml`, an `img` has `srcset="image.jpg,"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`srcset-attributes`](https://html.spec.whatwg.org/multipage/images.html#srcset-attributes) (4.8.4.2.1 Srcset attributes; checked 2026-12-03):

> If present, its value must consist of one or more image candidate strings, each separated from the next by a U+002C COMMA character (,).

> A valid non-empty URL that does not start or end with a U+002C COMMA character (,), referencing a non-interactive, optionally animated, image resource that is neither paged nor scripted.

## Expected result

Invalid. A comma separates two candidates, and there is no second one. A URL here may not end in a comma either.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i srcset-trailing-comma.epub -u --advisory` | ERROR RSC-005; INVALID | `srcset-trailing-comma.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck srcset-trailing-comma.epub -u` | no findings; VALID | `srcset-trailing-comma.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<img src="image.jpg" alt="A small gray square." srcset="image.jpg,"/>`. `image.jpg` is a generated 8×8 gray JPEG in the manifest.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
