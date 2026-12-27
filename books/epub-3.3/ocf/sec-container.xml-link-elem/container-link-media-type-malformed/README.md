# A `container.xml` `link` whose `media-type` is not a media type

- Book: `container-link-media-type-malformed.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/ocf/sec-container.xml-link-elem/container-link-media-type-malformed/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1071
- Issue: [#1071](https://github.com/veripublica/epub-test-books/issues/1071)
- Other clauses: RFC 2046 section 1, RFC 2045 section 5.1

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The book is the EPUB 3 template with \<links>\<link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/>\</links> after rootfiles in META-INF/container.xml (the valid set container-links), with one change: the link has media-type="oebps-package+xml", the valid value without its type and /. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. RFC 2046 gives a media type as a type and a subtype, and RFC 2045, to which it refers for the syntax, separates them with /. oebps-package+xml has no type and no /. No book in the library has a media-type value without a / in a package document or container.xml; rootfile-wrong-media-type has a well-formed media type of the wrong kind.

## Question

The book is the EPUB 3 template with `<links><link href="OEBPS/package.opf" rel="related" media-type="application/oebps-package+xml"/></links>` after `rootfiles` in `META-INF/container.xml` (the valid set `container-links`), with one change: the `link` has `media-type="oebps-package+xml"`, the valid value without its type and `/`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-container.xml-link-elem`](https://www.w3.org/TR/epub-33/#sec-container.xml-link-elem):

> media-type [optional]

> Identifies the type and format of the referenced resource.

> The value of the attribute MUST be a media type [rfc2046].

RFC 2046, [section 1](https://www.rfc-editor.org/rfc/rfc2046#section-1) (Introduction):

> The Content-Type field is used to specify the nature of the data in the body of a MIME entity, by giving media type and subtype identifiers, and by providing auxiliary information that may be required for certain media types.

RFC 2045, [section 5.1](https://www.rfc-editor.org/rfc/rfc2045#section-5.1) (Syntax of the Content-Type Header Field):

> content := "Content-Type" ":" type "/" subtype
>            *(";" parameter)

## Expected result

Invalid. RFC 2046 gives a media type as a type and a subtype, and RFC 2045, to which it refers for the syntax, separates them with `/`. `oebps-package+xml` has no type and no `/`. No book in the library has a `media-type` value without a `/` in a package document or `container.xml`; `rootfile-wrong-media-type` has a well-formed media type of the wrong kind.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i container-link-media-type-malformed.epub -u --advisory` | ERROR RSC-005; INVALID | `container-link-media-type-malformed.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck container-link-media-type-malformed.epub -u` | ERROR RSC-005; INVALID | `container-link-media-type-malformed.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same message.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`container-links` with the `link` `media-type` changed to `oebps-package+xml` (`container_links()` in `scripts/lib/ocfvariants.py`).

## History

- 2026-12-20: First version.
