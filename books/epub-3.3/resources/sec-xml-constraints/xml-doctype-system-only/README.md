# A document type with only the XHTML 1.1 system identifier

- Book: `xml-doctype-system-only.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/xml-doctype-system-only/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#734](https://github.com/veripublica/epub-test-books/issues/734)
- Other clauses: EPUB 3.3 `app-identifiers-allowed`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The DOCTYPE of content.xhtml has the system identifier of the XHTML 1.1 DTD and no public identifier. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A system identifier is an external identifier too, and the table in appendix B lists none for application/xhtml+xml.

## Question

The `DOCTYPE` of `content.xhtml` has the system identifier of the XHTML 1.1 DTD and no public identifier. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MAY only specify a document type declaration that references an external identifier appropriate for its media type — as defined in B. Allowed external identifiers — or that omits external identifiers [xml].

EPUB 3.3, [`app-identifiers-allowed`](https://www.w3.org/TR/epub-33/#app-identifiers-allowed):

> EPUB creators MAY use these external identifiers only in publication resources with the listed media types [rfc2046] specified in their manifest declarations.

## Expected result

Invalid. A system identifier is an external identifier too, and the table in appendix B lists none for `application/xhtml+xml`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i xml-doctype-system-only.epub -u --advisory` | ERROR HTM-004; INVALID | `xml-doctype-system-only.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck xml-doctype-system-only.epub -u` | ERROR HTM-004; INVALID | `xml-doctype-system-only.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, the `DOCTYPE` becomes `<!DOCTYPE html SYSTEM "http://www.w3.org/TR/xhtml11/DTD/xhtml11.dtd">`.

## History

- 2026-12-03: First version.
