# A `media` with two media queries (valid)

- Book: `style-media-query.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/style-media-query/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#860](https://github.com/veripublica/epub-test-books/issues/860)
- Other clauses: Media Queries Level 4 `mq-syntax`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a style element has media="print, (min-width: 30em)". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. print is a media type and (min-width: 30em) a condition, so both entries are media queries. This is a valid neighbor of style-media-trailing-comma.

## Question

In `content.xhtml`, a `style` element has `media="print, (min-width: 30em)"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-style-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-style-element) (4.2.6 The style element; checked 2026-12-03):

> The media attribute says which media the styles apply to. The value must be a valid media query list.

HTML Living Standard, [`mq`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#mq) (2.3.10 Media queries; checked 2026-12-03):

> A string is a valid media query list if it matches the `<media-query-list>` production of Media Queries.

Media Queries Level 4, [`mq-syntax`](https://www.w3.org/TR/mediaqueries-4/#mq-syntax) (3. Syntax):

> To parse a `<media-query-list>` production, parse a comma-separated list of component values, then parse each entry in the returned list as a `<media-query>`.

## Expected result

Valid. `print` is a media type and `(min-width: 30em)` a condition, so both entries are media queries. This is a valid neighbor of `style-media-trailing-comma`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i style-media-query.epub -u --advisory` | no findings; VALID | `style-media-query.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-media-query.epub -u` | no findings; VALID | `style-media-query.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The `head` of `content.xhtml` holds `<style media="print, (min-width: 30em)">p { margin: 0; }</style>`.

## History

- 2026-12-03: First version.
