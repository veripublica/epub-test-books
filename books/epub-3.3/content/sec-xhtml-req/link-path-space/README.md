# A link with a space in its path

- Book: `link-path-space.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-path-space/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#908](https://github.com/veripublica/epub-test-books/issues/908)
- Other clauses: URL Standard `url-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://example.org/a b.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A space is not a URL code point. It has to be written as %20. HTML allows spaces only before and after the URL.

## Question

In `content.xhtml`, a link has `href="http://example.org/a b.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-03):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`url-writing`](https://url.spec.whatwg.org/#url-writing) (4.3. URL writing; checked 2026-12-03):

> The URL code points are ASCII alphanumeric, U+0021 (!), U+0024 ($), U+0026 (&), U+0027 ('), U+0028 LEFT PARENTHESIS, U+0029 RIGHT PARENTHESIS, U+002A (*), U+002B (+), U+002C (,), U+002D (-), U+002E (.), U+002F (/), U+003A (:), U+003B (;), U+003D (=), U+003F (?), U+0040 (@), U+005F (_), U+007E (~), and code points in the range U+00A0 to U+10FFFD, inclusive, excluding surrogates and noncharacters.

## Expected result

Invalid. A space is not a URL code point. It has to be written as `%20`. HTML allows spaces only before and after the URL.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i link-path-space.epub -u --advisory` | ERROR RSC-020; INVALID | `link-path-space.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-path-space.epub -u` | ERROR RSC-020; INVALID | `link-path-space.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://example.org/a b.html">An example</a></p>`.

## History

- 2026-12-03: First version.
