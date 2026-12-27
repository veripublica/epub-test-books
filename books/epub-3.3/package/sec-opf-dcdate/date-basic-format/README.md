# A date in the basic format, `20100101` (valid)

- Book: `date-basic-format.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-opf-dcdate/date-basic-format/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the forms of ISO 8601 that its date check does not know
- Issue: [#1117](https://github.com/veripublica/epub-test-books/issues/1117)
- Other clauses: RFC 3339 Appendix A, RFC 5545 section 3.3.4

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The dc:date is 20100101, the basic format of a calendar date, with no hyphens. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid, with no warning for the date. ISO 8601 has this form, and EPUB 3.3 recommends ISO 8601.

## Question

The `dc:date` is `20100101`, the basic format of a calendar date, with no hyphens. Does a validator accept it without a warning?

## Clause

EPUB 3.3, [`sec-opf-dcdate`](https://www.w3.org/TR/epub-33/#sec-opf-dcdate):

> It is RECOMMENDED that the date string conform to [iso8601-1], particularly the subset expressed in W3C Date and Time Formats [datetime], as such strings are both human and machine readable.

Date and Time on the Internet: Timestamps (RFC 3339), [Appendix A](https://www.rfc-editor.org/rfc/rfc3339#appendix-A) (ISO 8601 Collected ABNF):

> datespec-full = datepart-fullyear date-month ["-"] date-mday

iCalendar (RFC 5545), [section 3.3.4](https://www.rfc-editor.org/rfc/rfc5545#section-3.3.4) (Date):

> The format for the value type is based on the [ISO.8601.2004] complete representation, basic format for a calendar date.

## Expected result

Valid, with no warning for the date. ISO 8601 has this form, and EPUB 3.3 recommends ISO 8601.

W3C Date and Time Formats does not have the form, but EPUB 3.3 names that subset with "particularly", so a value of the larger format follows the recommendation too. A note at usage level is fine; a warning would say that the value does not follow the recommendation. `date-time-no-zone` rests on the same reading.

The text of ISO 8601-1:2019 is not public, so it is not quoted here. RFC 3339 collected its grammar from the edition of 1988, for information only. The form is also in section 4.1.2.2 of the [2016 working draft of ISO 8601-1](https://www.loc.gov/standards/datetime/iso-tc154-wg5_n0038_iso_wd_8601-1_2016-02-16.pdf), which the Library of Congress publishes.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i date-basic-format.epub -u --advisory` | USAGE ADV-011; VALID | `date-basic-format.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck date-basic-format.epub -u` | WARNING OPF-053; VALID | `date-basic-format.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. Its note ADV-011 says that the value is not in the W3C format, which is true, and it is only advice. epubcheck gives the expected verdict, valid, but warns that the date does not follow the recommended syntax, and it does.

- **epubcheck: wrong error.** The message is a warning, and it names W3C Date and Time Formats as the recommended syntax. No upstream issue.

ADV-011 is an `--advisory` finding. It is not in epubveri's default output.

epubveri 0.62.0 gave the warning OPF-053 here. 0.63.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, `dc:date` is `20100101`.

## History

- 2026-12-27: First version.
