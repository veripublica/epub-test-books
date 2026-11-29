# `source-of` `pagination` on a `dc:source` (valid)

- Book: `source-of.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-source-of/source-of/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, from the EPUB 3.4 change log (w3c/epub-specs#3067)
- Issue: [#717](https://github.com/veripublica/epub-test-books/issues/717)
- Other clauses: EPUB 3.4 `sec-obs-conform`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The package has a dc:source with the ISBN of a print edition, urn:isbn:9780000000002, and a meta that refines it with source-of pagination. The navigation document has a page list. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. source-of may refine a dc:source, at most once, and pagination is its one allowed value. EPUB 3.4 lists source-of among its outdated features, which are still conforming.

## Question

The package has a `dc:source` refined by `source-of` `pagination`. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-source-of`](https://www.w3.org/TR/epub-33/#sec-source-of) (D.3.11 source-of):

> The source-of property indicates a unique aspect of an adapted source resource that has been retained in the EPUB publication. This specification defines the pagination value to indicate that the referenced dc:source element is the source of the pagebreak properties defined in the content.

> Allowed value(s): pagination Cardinality: zero or one Extends: dc:source

EPUB 3.4, [`sec-obs-conform`](https://www.w3.org/TR/epub-34/#sec-obs-conform) (E.1 Outdated features; Candidate Recommendation Draft, 25 November 2026):

> EPUB publications MAY include outdated features defined in this section, but their usage MUST conform to their referenced definitions.

> The Working Group advises that EPUB conformance checkers not issue alerts about the presence of outdated features in EPUB publications.

## Expected result

Valid. `source-of` refines a `dc:source`, once, with its one allowed value, `pagination`.

EPUB 3.4 lists `source-of` among its outdated features and replaces it with `pageBreakSource` (w3c/epub-specs#3067). An outdated feature is still conforming when it is used as defined, so the verdict is the same in both versions. The book is in the EPUB 3.3 tree because 3.3 is the version in force; 3.4 changes only the property's standing.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.51.2 | `epubveri -i source-of.epub -u --advisory` | USAGE OBS-001; VALID | `source-of.epubveri-0.51.2.txt` |
| epubcheck 5.4.0 | `epubcheck source-of.epub -u` | USAGE OBS-001; VALID | `source-of.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Both report USAGE OBS-001, "outdated", which is EPUB 3.4's classification. EPUB 3.4 advises conformance checkers not to alert about outdated features, and EPUB 3.3 does not call `source-of` outdated at all. USAGE OBS-001 does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with a `page-list` nav of one entry in `nav.xhtml` (`scripts/lib/navvariants.py`), and `<dc:source id="src">urn:isbn:9780000000002</dc:source>` with `<meta refines="#src" property="source-of">pagination</meta>` in the package metadata.

## History

- 2026-11-28: First version.
