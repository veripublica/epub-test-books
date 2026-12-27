# A `media` that ends in a comma

- Book: `style-media-trailing-comma.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/style-media-trailing-comma/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#858](https://github.com/veripublica/epub-test-books/issues/858)
- Other clauses: Media Queries Level 4 `mq-syntax`, CSS Syntax Level 3 `parse-comma-separated-list-of-component-values`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a style element has media="screen,". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Under the current CSS Syntax 3, a comma at the end of the list leaves no empty entry, so the list holds one media query, screen.

## Question

In `content.xhtml`, a `style` element has `media="screen,"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-style-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-style-element) (4.2.6 The style element; checked 2026-12-03):

> The media attribute says which media the styles apply to. The value must be a valid media query list.

HTML Living Standard, [`mq`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#mq) (2.3.10 Media queries; checked 2026-12-03):

> A string is a valid media query list if it matches the `<media-query-list>` production of Media Queries.

Media Queries Level 4, [`mq-syntax`](https://www.w3.org/TR/mediaqueries-4/#mq-syntax) (3. Syntax):

> To parse a `<media-query-list>` production, parse a comma-separated list of component values, then parse each entry in the returned list as a `<media-query>`.

CSS Syntax Level 3, [`parse-comma-separated-list-of-component-values`](https://www.w3.org/TR/css-syntax-3/#parse-comma-separated-list-of-component-values) (5.4.10 Parse a comma-separated list of component values; Candidate Recommendation Draft, 1 October 2026):

> While input is not empty:
>
> Consume a list of component values from input, with `<comma-token>` as the stop token, and append the result to groups.
>
> Discard a token from input.

## Expected result

Valid. For `screen,` the first pass of the loop appends `screen` and discards the comma. The input is then empty, so the loop ends with one entry, and `screen` is a media query.

The Editor's Draft of 24 December 2021 (section 5.3.11) repeated the step after a comma, and so produced an empty entry at the end; this set followed that reading until 2026-12-19 (#976). An empty entry between two queries is empty under both texts: `style-media-empty-entry` has `media="screen,,print"` and is invalid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i style-media-trailing-comma.epub -u --advisory` | no findings; VALID | `style-media-trailing-comma.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-media-trailing-comma.epub -u` | no findings; VALID | `style-media-trailing-comma.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 reported the trailing comma as an empty media query (RSC-005) here and called this book INVALID, following the earlier CSS Syntax text. 0.60.0, through styloria 0.26.0, is the first release with the fix.

## Build

The `head` of `content.xhtml` holds `<style media="screen,">p { margin: 0; }</style>`.

## History

- 2026-12-03: First version.
- 2026-12-19: Expected result changed from invalid to valid. The current CSS Syntax 3 (Candidate Recommendation Draft, 1 October 2026, section 5.4.10) drops a trailing comma without an empty entry; the set had followed the 2021 draft (#976, reported by paskal). epubcheck's missed mark is gone; epubveri's RSC-005 is now a wrong error. The empty-entry case moved to `style-media-empty-entry`.
