# An NCX with two `playOrder` values for one target (valid)

- Book: `playorder-same-target.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section2.4.2/playorder-same-target/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, which reports these values as errors, as epubcheck does
- Issue: [#1130](https://github.com/veripublica/epub-test-books/issues/1130)
- Other clauses: Z39.86-2005 section 8.4.3

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In toc.ncx, the first and the third navPoint both point to about.xhtml, with playOrder="1" and playOrder="3". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The values break a "should", not a "must"; a warning would fit. The DTD does not help: it declares playOrder as CDATA, so any value is valid against it.

## Question

In `toc.ncx`, the first and the third `navPoint` both point to `about.xhtml`, with `playOrder="1"` and `playOrder="3"`. Does a validator accept it?

## Clause

OPF 2.0.1, [`Section2.4.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.2):

> Although playOrder attributes are not used to sequence SMIL content, if present, they should contain valid values that reflect the linear document reading order.

What the values are in the standard the NCX comes from: ANSI/NISO Z39.86-2005, [section 8.4.3](https://dl.daisy.org/standards/z3986/2005/Z3986-2005.html) (playOrder Attribute):

> When the content elements of any pageTargets, navTargets, or navPoints reference the same SMIL time container, they must have the same playOrder value.

## Expected result

Valid. The values break a "should", not a "must"; a warning would fit. The DTD does not help: it declares `playOrder` as `CDATA`, so any value is valid against it.

The two entries point to the same place, so they should share a value.

OPF 2.0 asked the NCX to "comply with the additional normative requirements" of Z39.86-2005. OPF 2.0.1 shows that text as deleted, so the standard's rules for the values are no longer requirements for an EPUB 2 publication.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i playorder-same-target.epub -u --advisory` | WARNING RSC-017, WARNING RSC-017, USAGE ADV-009; VALID | `playorder-same-target.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck playorder-same-target.epub -u` | ERROR RSC-005, ERROR RSC-005; INVALID | `playorder-same-target.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. It gives a warning (RSC-017), which fits the "should". epubcheck does not agree: it reports the two values as an error (RSC-005).

- **epubcheck: wrong error.** No upstream issue.

ADV-009 is an `--advisory` finding. It is not in epubveri's default output.

epubveri 0.62.0 reported RSC-005 here and called this book INVALID. 0.63.0 is the first release with the fix.

## Build

The EPUB 2 template with one change. `toc.ncx` has a third `navPoint`, with `playOrder="3"`, that points to `about.xhtml`, as the first one does.

## History

- 2026-12-27: First version.
