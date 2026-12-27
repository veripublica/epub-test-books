# A date with a one-digit month and day, `2010-1-1`, EPUB 3 (valid, with a warning)

- Book: `date-one-digit-month.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-opf-dcdate/date-one-digit-month/build.py`
- Origin: built here
- Expected: valid, with a warning for the date
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1105](https://github.com/veripublica/epub-test-books/issues/1105)
- Other clauses: W3C Date and Time Formats `NOTE-datetime`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The dc:date is 2010-1-1. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid, with a warning for the date. The format is RECOMMENDED, so another one does not make the book invalid. 2010-1-1 is in neither format: ISO 8601-1 and W3C Date and Time Formats both write a month and a day with two digits.

## Question

The `dc:date` is `2010-1-1`. Does a validator accept the book, and does it warn about the date?

## Clause

EPUB 3.3, [`sec-opf-dcdate`](https://www.w3.org/TR/epub-33/#sec-opf-dcdate):

> It is RECOMMENDED that the date string conform to [iso8601-1], particularly the subset expressed in W3C Date and Time Formats [datetime], as such strings are both human and machine readable.

W3C Date and Time Formats, [`NOTE-datetime`](https://www.w3.org/TR/NOTE-datetime):

> Exactly the components shown here must be present, with exactly this punctuation.

## Expected result

Valid, with a warning for the date. The format is RECOMMENDED, so another one does not make the book invalid. `2010-1-1` is in neither format: ISO 8601-1 and W3C Date and Time Formats both write a month and a day with two digits.

In EPUB 2 the format is required: `epub-2.0.1/package/Section2.2.7/date-one-digit-month` (invalid).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i date-one-digit-month.epub -u --advisory` | WARNING OPF-053; VALID | `date-one-digit-month.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck date-one-digit-month.epub -u` | no findings; VALID | `date-one-digit-month.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: it calls the book valid and gives the warning (OPF-053). epubcheck calls the book valid too, but does not give the warning.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave only the advice ADV-011. 0.63.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `dc:date` is `2010-1-1`.

## History

- 2026-12-27: First version.
