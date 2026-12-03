# A `time` with `datetime="Z"` (valid)

- Book: `time-zone-z.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-zone-z/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#825](https://github.com/veripublica/epub-test-books/issues/825)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time has datetime="Z". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Z alone is a valid time-zone offset string.

## Question

In `content.xhtml`, a `time` has `datetime="Z"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> The datetime value of a time element must match one of the following syntaxes.

HTML Living Standard, [`time-zones`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#time-zones) (2.3.5.6 Time zones; checked 2026-12-03):

> A U+005A LATIN CAPITAL LETTER Z character (Z), allowed only if the time zone is UTC

## Expected result

Valid. `Z` alone is a valid time-zone offset string.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-zone-z.epub -u --advisory` | no findings; VALID | `time-zone-z.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-zone-z.epub -u` | ERROR RSC-005; INVALID | `time-zone-z.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>All times are in <time datetime="Z">UTC</time>.</p>`.

## History

- 2026-12-03: First version.
