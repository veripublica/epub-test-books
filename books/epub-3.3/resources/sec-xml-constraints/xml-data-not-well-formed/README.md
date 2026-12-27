# An XML data file of a foreign media type that is not well-formed

- Book: `xml-data-not-well-formed.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/xml-data-not-well-formed/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: paskal, in #1066
- Issue: [#1066](https://github.com/veripublica/epub-test-books/issues/1066)
- Other clauses: RFC 7303 section 9.6

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

It is exempt-wasm-module with module.wasm replaced by note.xml, listed as application/vnd.epub-test-books.note+xml (the media type of the EPUB 2 island sets), and script.js becomes fetch("note.xml");, which only fetches the file; the WebAssembly.instantiate of the base book goes. note.xml holds \<note xmlns="https://example.org/ns/note">A note., with no end tag. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. application/vnd.epub-test-books.note+xml ends in +xml, so it is an XML-based media type, so section 3.9 applies to note.xml, and a document whose root element is never closed is not well-formed XML. As in exempt-wasm-module, the file is not in the spine and not embedded in a content document, so it is an exempt resource and needs no fallback. Section 3.9 applies to "any publication resource" of an XML-based type, so the class of resource does not matter.

No book in the library has an exempt XML data file that is not well-formed.

## Question

It is `exempt-wasm-module` with `module.wasm` replaced by `note.xml`, listed as `application/vnd.epub-test-books.note+xml` (the media type of the EPUB 2 island sets), and `script.js` becomes `fetch("note.xml");`, which only fetches the file; the `WebAssembly.instantiate` of the base book goes. `note.xml` holds `<note xmlns="https://example.org/ns/note">A note.`, with no end tag. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> Any publication resource that is an XML-based media type [rfc2046]:

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

RFC 7303, [section 9.6](https://www.rfc-editor.org/rfc/rfc7303#section-9.6) (The '+xml' Naming Convention for XML-Based Media Types):

> This specification recommends the use of the '+xml' naming convention for identifying XML-based media types, in line with the recognition in [RFC6838] of structured syntax name suffixes.

## Expected result

Invalid. `application/vnd.epub-test-books.note+xml` ends in `+xml`, so it is an XML-based media type, so section 3.9 applies to `note.xml`, and a document whose root element is never closed is not well-formed XML. As in `exempt-wasm-module`, the file is not in the spine and not embedded in a content document, so it is an exempt resource and needs no fallback. Section 3.9 applies to "any publication resource" of an XML-based type, so the class of resource does not matter.

No book in the library has an exempt XML data file that is not well-formed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i xml-data-not-well-formed.epub -u --advisory` | FATAL RSC-016, USAGE OPF-097; INVALID | `xml-data-not-well-formed.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck xml-data-not-well-formed.epub -u` | USAGE OPF-097; VALID | `xml-data-not-well-formed.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result: FATAL RSC-016 is `note.xml`, which is not well-formed. epubcheck does not: it does not parse `note.xml`. Both give USAGE OPF-097, which says no content document references `note.xml`; `script.js` fetches it, which neither follows. It does not change the verdict.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output, except USAGE OPF-097, which needs `-u`. None is an `--advisory` finding.

epubveri 0.59.0 gave only USAGE OPF-097 here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

The EPUB 3 template, with `<script src="script.js"></script>` in the head of `content.xhtml` and `properties="scripted"` on its item. `OEBPS/script.js` (`application/javascript`) is `fetch("note.xml");`. `OEBPS/note.xml` (`application/vnd.epub-test-books.note+xml`) holds `<note xmlns="https://example.org/ns/note">A note.`, with no end tag. It is `exempt-wasm-module` with the module replaced.

## History

- 2026-12-20: First version.
