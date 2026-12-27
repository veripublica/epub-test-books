# A date and time with no time zone, `2010-01-01T00:00:00` (valid)

- Book: `date-time-no-zone.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-opf-dcdate/date-time-no-zone/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1106](https://github.com/veripublica/epub-test-books/issues/1106)
- Other clauses: Extended Date/Time Format (EDTF) `EDTF`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The dc:date is 2010-01-01T00:00:00, with no time zone. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. ISO 8601 has this form for a local time. W3C Date and Time Formats asks for a time zone, but EPUB 3.3 recommends ISO 8601 and names that subset with "particularly", so a value of the larger format follows the recommendation.

## Question

The `dc:date` is `2010-01-01T00:00:00`, with no time zone. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-opf-dcdate`](https://www.w3.org/TR/epub-33/#sec-opf-dcdate):

> It is RECOMMENDED that the date string conform to [iso8601-1], particularly the subset expressed in W3C Date and Time Formats [datetime], as such strings are both human and machine readable.

Extended Date/Time Format (EDTF), Library of Congress, a profile of ISO 8601, [`EDTF`](https://www.loc.gov/standards/datetime/):

> Complete representations for calendar date and (local) time of day

> '1985-04-12T23:20:30' refers to the date 1985 April 12th at 23:20:30 local time.

## Expected result

Valid. ISO 8601 has this form for a local time. W3C Date and Time Formats asks for a time zone, but EPUB 3.3 recommends ISO 8601 and names that subset with "particularly", so a value of the larger format follows the recommendation.

A note about the missing zone is fine at usage level. A warning would say that the value does not follow the recommendation, and it does.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.62.0 | `epubveri -i date-time-no-zone.epub -u --advisory` | USAGE ADV-011; VALID | `date-time-no-zone.epubveri-0.62.0.txt` |
| epubcheck 5.4.0 | `epubcheck date-time-no-zone.epub -u` | no findings; VALID | `date-time-no-zone.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri's note says that the value is not in the W3C format, which is true, and it is only advice.

ADV-011 is an `--advisory` finding. It is not in epubveri's default output.

## Build

In `OEBPS/package.opf`, `dc:date` is `2010-01-01T00:00:00`.

## History

- 2026-12-27: First version.
