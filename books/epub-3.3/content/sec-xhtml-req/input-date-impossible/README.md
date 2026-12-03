# A date `input` with a day that does not exist

- Book: `input-date-impossible.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-date-impossible/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#777](https://github.com/veripublica/epub-test-books/issues/777)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type date has value="2026-02-30". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The value has the form of a date, but February 2026 has 28 days.

## Question

In `content.xhtml`, an `input` of type `date` has `value="2026-02-30"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`date-state-(type=date)`](https://html.spec.whatwg.org/multipage/input.html#date-state-%28type=date%29) (4.10.5.1.7 Date state (type=date); checked 2026-12-03):

> The value attribute, if specified and not empty, must have a value that is a valid date string.

HTML Living Standard, [`dates`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#dates) (2.3.5.2 Dates; checked 2026-12-03):

> Two ASCII digits, representing day, in the range 1 ≤ day ≤ maxday where maxday is the number of days in the month month and year year

## Expected result

Invalid. The value has the form of a date, but February 2026 has 28 days.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-date-impossible.epub -u --advisory` | ERROR RSC-005; INVALID | `input-date-impossible.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-date-impossible.epub -u` | no findings; VALID | `input-date-impossible.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="date" value="2026-02-30" aria-label="Date"/></p>`.

## History

- 2026-12-03: First version.
