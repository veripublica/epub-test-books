# An NCX with one `playOrder` value on two targets (valid)

- Book: `playorder-repeated.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.2/playorder-repeated/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, which reports these values as errors, as epubcheck does
- Issue: [#1127](https://github.com/veripublica/epub-test-books/issues/1127)
- Other clauses: Z39.86-2005 section 8.4.3

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In toc.ncx, both navPoint elements have playOrder="1", and they point to different documents. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The values break a "should", not a "must"; a warning would fit. The DTD does not help: it declares playOrder as CDATA, so any value is valid against it.

## Question

In `toc.ncx`, both `navPoint` elements have `playOrder="1"`, and they point to different documents. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> Although playOrder attributes are not used to sequence SMIL content, if present, they should contain valid values that reflect the linear document reading order.

What the values are in the standard the NCX comes from: ANSI/NISO Z39.86-2005, [section 8.4.3](https://dl.daisy.org/standards/z3986/2005/Z3986-2005.html) (playOrder Attribute):

> playOrder must increase by one for each unique SMIL time container referenced by any pageTarget, navTarget or navPoint.

## Expected result

Valid. The values break a "should", not a "must"; a warning would fit. The DTD does not help: it declares `playOrder` as `CDATA`, so any value is valid against it.

The two entries point to different places, so they should not share a value.

OPF 2.0 asked the NCX to "comply with the additional normative requirements" of Z39.86-2005. OPF 2.0.1 shows that text as deleted, so the standard's rules for the values are no longer requirements for an EPUB 2 publication.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i playorder-repeated.epub -u --advisory` | WARNING RSC-017, WARNING RSC-017; VALID | `playorder-repeated.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck playorder-repeated.epub -u` | ERROR RSC-005, ERROR RSC-005; INVALID | `playorder-repeated.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. It gives a warning (RSC-017), which fits the "should". epubcheck does not agree: it reports the repeated value as an error (RSC-005).

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.62.0 reported RSC-005 here and called this book INVALID. 0.63.0 is the first release with the fix.

## Build

The EPUB 2 template with one change. In `toc.ncx`, the second `navPoint` has `playOrder="1"` in place of `playOrder="2"`.

## History

- 2026-12-27: First version.
