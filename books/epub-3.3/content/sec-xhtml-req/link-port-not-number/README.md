# A link whose port is not a number

- Book: `link-port-not-number.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-port-not-number/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#903](https://github.com/veripublica/epub-test-books/issues/903)
- Other clauses: URL Standard `url-writing`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has href="http://example.org:example.org/a.html". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. What follows the colon after the host is the port, and example.org is not a number.

## Question

In `content.xhtml`, a link has `href="http://example.org:example.org/a.html"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`links-created-by-a-and-area-elements`](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements) (4.6.2 Links created by a and area elements; checked 2026-12-03):

> The href attribute on a and area elements must have a value that is a valid URL potentially surrounded by spaces.

URL Standard, [`url-writing`](https://url.spec.whatwg.org/#url-writing) (4.3. URL writing; checked 2026-12-03):

> A URL-port string must be one of the following:

> the empty string

> one or more ASCII digits representing a decimal number that is a 16-bit unsigned integer.

## Expected result

Invalid. What follows the colon after the host is the port, and `example.org` is not a number.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i link-port-not-number.epub -u --advisory` | no findings; VALID | `link-port-not-number.epubveri-0.54.0.txt` |
| epubveri 0.54.1 | `epubveri -i link-port-not-number.epub -u --advisory` | ERROR RSC-020; INVALID | `link-port-not-number.epubveri-0.54.1.txt` |
| epubcheck 5.4.0 | `epubcheck link-port-not-number.epub -u` | ERROR RSC-020; INVALID | `link-port-not-number.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages. epubveri 0.54.0 reported nothing; 0.54.1 reports the error.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="http://example.org:example.org/a.html">An example</a></p>`.

## History

- 2026-12-03: First version.
