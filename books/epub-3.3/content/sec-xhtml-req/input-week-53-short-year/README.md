# A week `input` with week 53 of a 52-week year, `2027-W53`

- Book: `input-week-53-short-year.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-week-53-short-year/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #992
- Issue: [#992](https://github.com/veripublica/epub-test-books/issues/992)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type week has value="2027-W53". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 1 January 2027 is a Friday, so week-year 2027 has 52 weeks and maxweek is 52. The value has the form of a week string, but week 53 does not exist in 2027. It is the week counterpart of input-date-impossible. 2026-W53 would be valid: 1 January 2026 is a Thursday, so week-year 2026 has 53 weeks.

## Question

In `content.xhtml`, an `input` of type `week` has `value="2027-W53"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`week-state-(type=week)`](https://html.spec.whatwg.org/multipage/input.html#week-state-%28type=week%29) (4.10.5.1.9 Week state (type=week)):

> The value attribute, if specified and not empty, must have a value that is a valid week string.

HTML Living Standard, [`weeks`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#weeks) (2.3.5.8 Weeks):

> A week-year with a number year has 53 weeks if it corresponds to either a year year in the proleptic Gregorian calendar that has a Thursday as its first day (January 1st), or a year year in the proleptic Gregorian calendar that has a Wednesday as its first day (January 1st) and where year is a number divisible by 400, or a number divisible by 4 but not by 100. All other week-years have 52 weeks.

> Two ASCII digits, representing the week week, in the range 1 ≤ week ≤ maxweek, where maxweek is the week number of the last day of week-year year

## Expected result

Invalid. 1 January 2027 is a Friday, so week-year 2027 has 52 weeks and maxweek is 52. The value has the form of a week string, but week 53 does not exist in 2027. It is the week counterpart of `input-date-impossible`. `2026-W53` would be valid: 1 January 2026 is a Thursday, so week-year 2026 has 53 weeks.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i input-week-53-short-year.epub -u --advisory` | ERROR RSC-005; INVALID | `input-week-53-short-year.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-week-53-short-year.epub -u` | ERROR RSC-005; INVALID | `input-week-53-short-year.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`input-week-value` with `value="2026-W05"` changed to `value="2027-W53"`.

## History

- 2026-12-19: First version.
