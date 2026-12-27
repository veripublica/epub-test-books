# An NCX whose `playOrder` values start at 2 (valid)

- Book: `playorder-starts-at-2.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.2/playorder-starts-at-2/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, which reports these values as errors, as epubcheck does
- Issue: [#1129](https://github.com/veripublica/epub-test-books/issues/1129)
- Other clauses: Z39.86-2005 section 8.4.3

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In toc.ncx, the two navPoint elements have playOrder="2" and playOrder="3". No element has 1. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. OPF 2.0.1 only says that the values "should" reflect the reading order, and these do. The DTD sets no rule for them: it declares playOrder as CDATA, so any value is valid against it.

## Question

In `toc.ncx`, the two `navPoint` elements have `playOrder="2"` and `playOrder="3"`. No element has 1. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> Although playOrder attributes are not used to sequence SMIL content, if present, they should contain valid values that reflect the linear document reading order.

What the values are in the standard the NCX comes from: ANSI/NISO Z39.86-2005, [section 8.4.3](https://dl.daisy.org/standards/z3986/2005/Z3986-2005.html) (playOrder Attribute):

> playOrder is a positive integer; the first playOrder value in a document shall be 1.

## Expected result

Valid. OPF 2.0.1 only says that the values "should" reflect the reading order, and these do. The DTD sets no rule for them: it declares `playOrder` as `CDATA`, so any value is valid against it.

The values only start one too high.

OPF 2.0 asked the NCX to "comply with the additional normative requirements" of Z39.86-2005. OPF 2.0.1 shows that text as deleted, so the standard's rules for the values are no longer requirements for an EPUB 2 publication.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i playorder-starts-at-2.epub -u --advisory` | USAGE RSC-025, USAGE RSC-025, USAGE RSC-025; VALID | `playorder-starts-at-2.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck playorder-starts-at-2.epub -u` | ERROR RSC-005, ERROR RSC-005, ERROR RSC-005; INVALID | `playorder-starts-at-2.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: it mentions the missing 1 only in a usage note (RSC-025). epubcheck does not: it reports the missing 1 as an error (RSC-005).

- **epubcheck: wrong error.** No upstream issue.

The epubveri USAGE messages here need `-u`. None is an `--advisory` finding.

epubveri 0.62.0 reported RSC-005 here and called this book INVALID. 0.63.0 is the first release with the fix.

## Build

The EPUB 2 template with one change. In `toc.ncx`, the `navPoint` elements have `playOrder="2"` and `playOrder="3"` in place of 1 and 2.

## History

- 2026-12-27: First version.
