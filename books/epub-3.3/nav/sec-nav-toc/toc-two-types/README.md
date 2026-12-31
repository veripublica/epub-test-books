# A `toc` nav with a second `epub:type` value (valid)

- Book: `toc-two-types.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-toc/toc-two-types/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1203](https://github.com/veripublica/epub-test-books/issues/1203)
- Other clauses: EPUB 3.3 `sec-epub-type-attribute`, EPUB 3.3 `sec-nav-content-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The nav of the table of contents has epub:type="toc backmatter". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The value of epub:type is a list, and toc is in it, so this is the one toc nav that the document must have.

## Question

The `nav` of the table of contents has `epub:type="toc backmatter"`. Does a validator see that the navigation document has a `toc` nav?

## Clause

EPUB 3.3, [`sec-nav-toc`](https://www.w3.org/TR/epub-33/#sec-nav-toc):

> The primary navigational hierarchy of an EPUB publication is defined in a nav element [html] whose epub:type attribute set to the value "toc" [epub-ssv-11] (i.e., the toc nav element).

EPUB 3.3, [`sec-epub-type-attribute`](https://www.w3.org/TR/epub-33/#sec-epub-type-attribute):

> A whitespace-separated list of property values, with restrictions as defined in D.1 Vocabulary association mechanisms.

EPUB 3.3, [`sec-nav-content-req`](https://www.w3.org/TR/epub-33/#sec-nav-content-req):

> MUST include exactly one toc nav element as defined in 7.4.2 The toc nav element.

## Expected result

Valid. The value of `epub:type` is a list, and `toc` is in it, so this is the one `toc` nav that the document must have.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i toc-two-types.epub -u --advisory` | ERROR RSC-005; INVALID | `toc-two-types.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck toc-two-types.epub -u` | no findings; VALID | `toc-two-types.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, the `epub:type` of the `nav` is changed from `toc` to `toc backmatter`.

## History

- 2027-01-01: First version.
