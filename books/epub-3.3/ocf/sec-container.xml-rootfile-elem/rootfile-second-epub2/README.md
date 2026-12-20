# A second rootfile that references an EPUB 2 package document

- Book: `rootfile-second-epub2.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-rootfile-elem/rootfile-second-epub2/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1019
- Issue: [#1019](https://github.com/veripublica/epub-test-books/issues/1019)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

META-INF/container.xml lists OEBPS/package.opf, the EPUB 3 template's package, then OEBPS2/package.opf. OEBPS2/ holds the EPUB 2 template's OEBPS/ files: a package document with version="2.0", its NCX and its XHTML 1.1 content documents, which conform to EPUB 2.0.1 on their own. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The first package document conforms to EPUB 3.3 and the second to EPUB 2.0.1. The only book in the library with two package rootfiles is the EPUB 2 rootfile-two-opf, whose two packages are copies of one another, so no existing book tests whether two package documents have the same version. The valid twin, with an EPUB 3 package in OEBPS2/, is rootfiles-two-epub3.

## Question

`META-INF/container.xml` lists `OEBPS/package.opf`, the EPUB 3 template's package, then `OEBPS2/package.opf`. `OEBPS2/` holds the EPUB 2 template's `OEBPS/` files: a package document with `version="2.0"`, its NCX and its XHTML 1.1 content documents, which conform to EPUB 2.0.1 on their own. Does a validator reject the mix of versions?

## Clause

EPUB 3.3, [`sec-container.xml-rootfile-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-rootfile-elem):

> If an EPUB creator defines more than one rootfile element, each MUST reference a package document that conforms to the same version of EPUB. Each package document represents one rendering of the EPUB publication.

## Expected result

Invalid. The first package document conforms to EPUB 3.3 and the second to EPUB 2.0.1. The only book in the library with two package rootfiles is the EPUB 2 `rootfile-two-opf`, whose two packages are copies of one another, so no existing book tests whether two package documents have the same version. The valid twin, with an EPUB 3 package in `OEBPS2/`, is `rootfiles-two-epub3`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i rootfile-second-epub2.epub -u --advisory` | ERROR PKG-013, WARNING RSC-017; INVALID | `rootfile-second-epub2.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck rootfile-second-epub2.epub -u` | WARNING RSC-019, WARNING RSC-017, ERROR RSC-005, ERROR RSC-005, ERROR RSC-005, ERROR RSC-005, USAGE OBS-001, USAGE OBS-001, USAGE OBS-001, USAGE OBS-001, USAGE OBS-001, USAGE OBS-001, USAGE OBS-001, ERROR RSC-005, ERROR RSC-005, ERROR HTM-004, ERROR RSC-005, ERROR HTM-004, ERROR RSC-005, USAGE OBS-001; INVALID | `rootfile-second-epub2.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri reports the mix of renditions (PKG-013). epubcheck checks `OEBPS2/package.opf` and its documents against EPUB 3 and reports what EPUB 2 allows and EPUB 3 does not, starting with `version="2.0"` (RSC-005, HTM-004, OBS-001).

WARNING RSC-017, from both, and WARNING RSC-019, from epubcheck, come from EPUB Multiple-Rendition Publications, not from EPUB 3.3: it recommends a `META-INF/metadata.xml` file and a rendition selection attribute on every rootfile after the first. Neither changes the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`META-INF/container.xml` lists `OEBPS/package.opf`, the EPUB 3 package, then `OEBPS2/package.opf`. `OEBPS2/` holds the EPUB 2 template's `OEBPS/` files for this book: a package document with `version="2.0"`, its NCX and its XHTML 1.1 content documents (`rootfile_second()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-19: First version.
