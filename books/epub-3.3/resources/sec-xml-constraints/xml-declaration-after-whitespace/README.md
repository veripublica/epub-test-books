# An EPUB 3 content document with a line break before the XML declaration

- Book: `xml-declaration-after-whitespace.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/xml-declaration-after-whitespace/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the `xml_error` kinds of its 0.57.0 (note of 2026-12-09)
- Issue: [#946](https://github.com/veripublica/epub-test-books/issues/946)
- Other clauses: XML 1.0 `sec-prolog-dtd`; XML 1.0 `sec-pi`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml begins with a line break, and the XML declaration \<?xml version="1.0" encoding="UTF-8"?> follows it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An XML declaration may stand only at the very start of a document: the prolog begins with it, and the white space that may come before other parts of the prolog comes after it. After the line break, <?xml cannot be a processing instruction either, because production [17] leaves the target name xml, in any case, out of PITarget. So the document is not well-formed XML.

## Question

`content.xhtml` begins with a line break, and the XML declaration `<?xml version="1.0" encoding="UTF-8"?>` follows it. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`sec-prolog-dtd`](https://www.w3.org/TR/xml/#sec-prolog-dtd) (2.8 Prolog and Document Type Declaration):

> [22] prolog ::= XMLDecl? Misc* (doctypedecl Misc*)?

XML 1.0, Fifth Edition, [`NT-PITarget`](https://www.w3.org/TR/xml/#NT-PITarget) (2.6 Processing Instructions):

> [17] PITarget ::= Name - (('X' | 'x') ('M' | 'm') ('L' | 'l'))

## Expected result

Invalid. An XML declaration may stand only at the very start of a document: the prolog begins with it, and the white space that may come before other parts of the prolog comes after it. After the line break, `<?xml` cannot be a processing instruction either, because production [17] leaves the target name `xml`, in any case, out of `PITarget`. So the document is not well-formed XML.

Deleting the line break is the repair, and it changes nothing a reader shows.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i xml-declaration-after-whitespace.epub -u --advisory` | FATAL RSC-016; INVALID | `xml-declaration-after-whitespace.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck xml-declaration-after-whitespace.epub -u` | FATAL RSC-016; INVALID | `xml-declaration-after-whitespace.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` is the template's document with one line feed (U+000A) added before its first byte.

## History

- 2026-12-09: First version.
- 2026-12-19: The expected result rests on production [17], `PITarget`, which leaves `xml` out of processing instruction targets, rather than on the sentence reserving such names (#980). The expected result is unchanged.
