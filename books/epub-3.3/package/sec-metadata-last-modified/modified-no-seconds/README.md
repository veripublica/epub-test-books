# `dcterms:modified` without seconds

- Book: `modified-no-seconds.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-metadata-last-modified/modified-no-seconds/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #983
- Issue: [#983](https://github.com/veripublica/epub-test-books/issues/983)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The dcterms:modified value stops at the minutes, 2026-12-19T00:00Z, with no seconds. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The format has seconds, and the value stops at minutes.

## Question

The `dcterms:modified` value stops at the minutes, `2026-12-19T00:00Z`, with no seconds. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-metadata-last-modified`](https://www.w3.org/TR/epub-33/#sec-metadata-last-modified):

> The value of this property MUST be an [iso8601-1] complete representation of a date and time of day matching the extended format: YYYY-MM-DDThh:mm:ssZ

## Expected result

Invalid. The format has seconds (`ss`), and the value stops at minutes. `modified-no-zulu` changes the time zone; this set leaves the `Z` and drops the seconds.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i modified-no-seconds.epub -u --advisory` | ERROR RSC-005; INVALID | `modified-no-seconds.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck modified-no-seconds.epub -u` | ERROR RSC-005; INVALID | `modified-no-seconds.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/package.opf`, the seconds and the colon before them are taken out of `dcterms:modified` (`modified_no_seconds()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-19: First version.
