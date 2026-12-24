# A second `dcterms:modified` with `refines` to a manifest item

- Book: `modified-refines-item.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/package/sec-metadata-last-modified/modified-refines-item/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #996
- Issue: [#996](https://github.com/veripublica/epub-test-books/issues/996)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

Start from modified-twice, and give the second dcterms:modified the attribute refines="#content", so that it describes content.xhtml and not the publication. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. One dcterms:modified describes the publication; the second has a refines that references the manifest item content, so its subject differs. This is the valid twin of modified-twice. A checker that counts every dcterms:modified would reject it.

## Question

Start from `modified-twice`, and give the second `dcterms:modified` the attribute `refines="#content"`, so that it describes `content.xhtml` and not the publication. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-metadata-last-modified`](https://www.w3.org/TR/epub-33/#sec-metadata-last-modified):

> The metadata section MUST contain exactly one dcterms:modified property [dcterms] containing the last modification date.

> EPUB creators MAY specify additional modified properties in the package document metadata, but they MUST have a different subject (i.e., they require a refines attribute that references an element or resource).

## Expected result

Valid. One `dcterms:modified` describes the publication; the second has a `refines` that references the manifest item `content`, so its subject differs. This is the valid twin of `modified-twice`. A checker that counts every `dcterms:modified` would reject it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i modified-refines-item.epub -u --advisory` | no findings; VALID | `modified-refines-item.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck modified-refines-item.epub -u` | no findings; VALID | `modified-refines-item.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. Both report nothing.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 reported ERROR RSC-005, "package metadata must have exactly one dcterms:modified meta element", here and called this book INVALID: it counted the `dcterms:modified` that refines `content` as a second one for the publication. 0.60.0 is the first release with the fix.

## Build

After the publication's `dcterms:modified`, `OEBPS/package.opf` has `<meta property="dcterms:modified" refines="#content">2026-01-01T00:00:00Z</meta>` (`modified_refines_item()` in `scripts/lib/packagevariants.py`).

## History

- 2026-12-19: First version.
