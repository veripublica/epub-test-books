# A date of two digits, `10`

- Book: `date-two-digits.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.2.7/date-two-digits/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for places where it still follows epubcheck instead of the specification
- Issue: [#1104](https://github.com/veripublica/epub-test-books/issues/1104)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The publication date is 10. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A date without a time starts with a required 4-digit year.

## Question

The publication date is `10`. Does a validator reject it?

## Clause

OPF 2.0.1, [`Section2.2.7`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.2.7):

> Date of publication, in the format defined by "Date and Time Formats" at http://www.w3.org/TR/NOTE-datetime and by ISO 8601 on which it is based. In particular, dates without times are represented in the form YYYY[-MM[-DD]]: a required 4-digit year, an optional 2-digit month, and if the month is given, an optional 2-digit day of month.

## Expected result

Invalid. A date without a time starts with a required 4-digit year.

"Required" is a key word of RFC 2119 in OPF 2.0.1, in lower case too (§ 1.4).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i date-two-digits.epub -u --advisory` | ERROR OPF-054; INVALID | `date-two-digits.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck date-two-digits.epub -u` | no findings; VALID | `date-two-digits.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: OPF-054 is the form of the date. epubcheck does not: it reports nothing.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 gave only the advice ADV-011 and called this book VALID. 0.63.0 is the first release with the fix.

## Build

In `OEBPS/package.opf`, the `dc:date` with `opf:event="publication"` is `10`.

## History

- 2026-12-27: First version.
