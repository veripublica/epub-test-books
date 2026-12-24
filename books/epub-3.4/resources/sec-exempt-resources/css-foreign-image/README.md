# A foreign image used from CSS, with no fallback (invalid)

- Book: `css-foreign-image.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.4/resources/sec-exempt-resources/css-foreign-image/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, from the EPUB 3.4 exempt resources
- Issue: [#719](https://github.com/veripublica/epub-test-books/issues/719)
- Other clauses: EPUB 3.4 `sec-foreign-resources`; EPUB 3.3 `sec-exempt-resources` (the twin set `epub-3.3/resources/sec-exempt-resources/css-foreign-image`)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml links style.css, which holds p { background-image: url(image.bmp); }. image.bmp is a small gray BMP, image/bmp, a foreign resource, and it has no fallback. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. EPUB 3.4 says a foreign image referenced from a url function in a CSS style sheet is not an exempt resource, so it needs a fallback, and it has none.

## Question

`style.css` sets `background-image: url(image.bmp)`, and `image.bmp` is a foreign resource with no fallback. Does a validator reject the book?

## Clause

EPUB 3.4, [`sec-foreign-resources`](https://www.w3.org/TR/epub-34/#sec-foreign-resources) (3.3 Foreign resources; Candidate Recommendation Draft, 25 November 2026):

> Fallbacks MUST be provided for foreign resources.

EPUB 3.4, [`sec-exempt-resources`](https://www.w3.org/TR/epub-34/#sec-exempt-resources) (3.4 Exempt resources; Candidate Recommendation Draft, 25 November 2026):

> A foreign image resource referenced from a url function [css-values] in a CSS style sheet is an example of a resource not exempted by this rule as it would result in the non-core media type format being displayed.

## Expected result

Invalid. `image/bmp` is not a core media type, so `image.bmp` is a foreign resource. EPUB 3.4 says a foreign image used from a CSS `url()` is not exempt, so it needs a fallback, and there is none.

EPUB 3.3 does not name CSS, but its list of ways to embed a resource is introduced by "e.g.", and none of its exemptions covers an image displayed in a content document. So the same book is invalid under EPUB 3.3 too: see the twin set `epub-3.3/resources/sec-exempt-resources/css-foreign-image`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i css-foreign-image.epub -u --advisory` | ERROR RSC-032; INVALID | `css-foreign-image.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-foreign-image.epub -u` | ERROR RSC-032; INVALID | `css-foreign-image.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" href="style.css"/>` in the head of `content.xhtml`, `OEBPS/style.css` (`text/css`) holding `p { background-image: url(image.bmp); }`, and `OEBPS/image.bmp` (`image/bmp`), a small gray BMP from `scripts/lib/minimedia.py`, with no fallback.

## History

- 2026-11-28: First version.
- 2026-11-30: EPUB 3.3 twin added. The earlier note said EPUB 3.3 was unclear here; read in full, its exemptions do not cover this case.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
