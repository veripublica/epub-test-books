# A `media` with an empty entry between two queries

- Book: `style-media-empty-entry.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/style-media-empty-entry/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #976
- Issue: [#987](https://github.com/veripublica/epub-test-books/issues/987)
- Other clauses: Media Queries Level 4 `mq-syntax`, CSS Syntax Level 3 `parse-comma-separated-list-of-component-values`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a style element has media="screen,,print". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Between the two commas there is an empty entry, and an empty entry is not a media query.

## Question

In `content.xhtml`, a `style` element has `media="screen,,print"`. Does a validator reject it?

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

Invalid. Between the two commas there is an empty entry, and an empty entry is not a media query.

The loop appends `screen` and discards the first comma. The input is not empty, so the next pass stops at once at the second comma and appends an empty entry, then discards that comma; the last pass appends `print`. The 2021 Editor's Draft of CSS Syntax gives the same empty entry. A comma at the end of the list is a different case, valid under the current text: `style-media-trailing-comma`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i style-media-empty-entry.epub -u --advisory` | ERROR RSC-005; INVALID | `style-media-empty-entry.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-media-empty-entry.epub -u` | no findings; VALID | `style-media-empty-entry.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The `head` of `content.xhtml` holds `<style media="screen,,print">p { margin: 0; }</style>`.

## History

- 2026-12-19: First version.
