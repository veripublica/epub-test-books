# A date and time `input` with a `T` in its value (valid)

- Book: `input-datetime-local-value.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-datetime-local-value/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#769](https://github.com/veripublica/epub-test-books/issues/769)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type datetime-local has value="2026-01-05T10:00". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A valid local date and time string has a T or a space between the date and the time.

## Question

In `content.xhtml`, an `input` of type `datetime-local` has `value="2026-01-05T10:00"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`local-date-and-time-state-(type=datetime-local)`](https://html.spec.whatwg.org/multipage/input.html#local-date-and-time-state-%28type=datetime-local%29) (4.10.5.1.11 Local Date and Time state (type=datetime-local); checked 2026-12-03):

> The value attribute, if specified and not empty, must have a value that is a valid local date and time string.

HTML Living Standard, [`local-dates-and-times`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#local-dates-and-times) (2.3.5.5 Local dates and times; checked 2026-12-03):

> A U+0054 LATIN CAPITAL LETTER T character (T) or a U+0020 SPACE character

## Expected result

Valid. A valid local date and time string has a `T` or a space between the date and the time.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-datetime-local-value.epub -u --advisory` | no findings; VALID | `input-datetime-local-value.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-datetime-local-value.epub -u` | ERROR RSC-005; INVALID | `input-datetime-local-value.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="datetime-local" value="2026-01-05T10:00" aria-label="Date and time"/></p>`.

## History

- 2026-12-03: First version.
