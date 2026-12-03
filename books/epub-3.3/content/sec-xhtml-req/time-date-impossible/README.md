# A `time` with a day that does not exist

- Book: `time-date-impossible.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/time-date-impossible/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#840](https://github.com/veripublica/epub-test-books/issues/840)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a time has datetime="2026-02-30". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value has the form of a date, but February 2026 has 28 days, and it matches no other syntax.

## Question

In `content.xhtml`, a `time` has `datetime="2026-02-30"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-time-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-time-element) (4.5.14 The time element; checked 2026-12-03):

> The datetime value of a time element must match one of the following syntaxes.

HTML Living Standard, [`dates`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#dates) (2.3.5.2 Dates; checked 2026-12-03):

> Two ASCII digits, representing day, in the range 1 ≤ day ≤ maxday where maxday is the number of days in the month month and year year

## Expected result

Invalid. The value has the form of a date, but February 2026 has 28 days, and it matches no other syntax.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i time-date-impossible.epub -u --advisory` | ERROR RSC-005; INVALID | `time-date-impossible.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck time-date-impossible.epub -u` | no findings; VALID | `time-date-impossible.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>It was <time datetime="2026-02-30">at the end of February</time>.</p>`.

## History

- 2026-12-03: First version.
