# Two rootfiles, each an EPUB 3 package document

- Book: `rootfiles-two-epub3.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-rootfiles-elem/rootfiles-two-epub3/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: paskal, in #1018
- Issue: [#1018](https://github.com/veripublica/epub-test-books/issues/1018)
- Other clauses: EPUB 3.3 `sec-container.xml-rootfile-elem`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

META-INF/container.xml lists OEBPS/package.opf, then OEBPS2/package.opf. OEBPS2/ holds a copy of the template's OEBPS/ files, so the second package document is an EPUB 3 package with its own content documents and navigation document. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Both package documents conform to EPUB 3.3. Unlike OCF 2.0.1, which says only one such rootfile SHOULD be included (rootfile-two-opf), EPUB 3.3 sets no limit and no recommendation on the number; its note says the specification "does not define how to interpret, or select from, the available options". The library has no EPUB 3 book with more than one rootfile. The second rendition sits in its own folder so that the invalid twin, rootfile-second-epub2 (an EPUB 2 package in OEBPS2/), differs from this book only in that folder's files.

## Question

`META-INF/container.xml` lists `OEBPS/package.opf`, then `OEBPS2/package.opf`. `OEBPS2/` holds a copy of the template's `OEBPS/` files, so the second package document is an EPUB 3 package with its own content documents and navigation document. Does a validator accept the book?

## Clause

EPUB 3.3, [`sec-container.xml-rootfiles-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-rootfiles-elem), the content model of `rootfiles`:

> rootfile [1 or more]

EPUB 3.3, [`sec-container.xml-rootfile-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-rootfile-elem):

> If an EPUB creator defines more than one rootfile element, each MUST reference a package document that conforms to the same version of EPUB. Each package document represents one rendering of the EPUB publication.

## Expected result

Valid. Both package documents conform to EPUB 3.3. Unlike OCF 2.0.1, which says only one such rootfile SHOULD be included (`rootfile-two-opf`), EPUB 3.3 sets no limit and no recommendation on the number; its note says the specification "does not define how to interpret, or select from, the available options". The library has no EPUB 3 book with more than one rootfile. The second rendition sits in its own folder so that the invalid twin, `rootfile-second-epub2` (an EPUB 2 package in `OEBPS2/`), differs from this book only in that folder's files.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i rootfiles-two-epub3.epub -u --advisory` | WARNING RSC-019, WARNING RSC-017; VALID | `rootfiles-two-epub3.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck rootfiles-two-epub3.epub -u` | WARNING RSC-019, WARNING RSC-017; VALID | `rootfiles-two-epub3.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

WARNING RSC-019 and WARNING RSC-017, from both, come from EPUB Multiple-Rendition Publications, not from EPUB 3.3: it recommends a `META-INF/metadata.xml` file and a rendition selection attribute on every rootfile after the first. Neither changes the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`META-INF/container.xml` lists `OEBPS/package.opf`, then `OEBPS2/package.opf`. `OEBPS2/` holds a copy of the book's `OEBPS/` files: the package document, `about.xhtml`, `content.xhtml` and `nav.xhtml` (`rootfile_second()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-19: First version.
