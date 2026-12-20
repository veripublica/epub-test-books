# An `html` start tag with spaces around the `=` of `xmlns` (valid)

- Book: `xmlns-spaces-around-equals.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/xmlns-spaces-around-equals/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epublift, after the upgrade bugs in [ePubLift/epublift#81](https://github.com/ePubLift/epublift/issues/81) (note of 2026-12-18)
- Issue: [#957](https://github.com/veripublica/epub-test-books/issues/957)
- Other clauses: XML 1.0 `NT-Eq`; Namespaces in XML 1.0 `ns-decl`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the html start tag has xmlns = "http://www.w3.org/1999/xhtml", with a space on each side of =. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. XML allows white space on either side of the = between an attribute name and its value, and xmlns is an attribute like any other. A tool that looks only for the spelling without spaces and adds a second xmlns makes the document not well-formed.

## Question

In `content.xhtml`, the `html` start tag has `xmlns = "http://www.w3.org/1999/xhtml"`, with a space on each side of `=`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`NT-Eq`](https://www.w3.org/TR/xml/#NT-Eq) (2.8 Prolog and Document Type Declaration):

> Eq ::= S? '=' S?

XML 1.0, Fifth Edition, [`NT-Attribute`](https://www.w3.org/TR/xml/#NT-Attribute) (3.1 Start-Tags, End-Tags, and Empty-Element Tags):

> Attribute ::= Name Eq AttValue

Namespaces in XML 1.0, Third Edition, [`ns-decl`](https://www.w3.org/TR/xml-names/#ns-decl) (3 Declaring Namespaces):

> A namespace (or more precisely, a namespace binding) is declared using a family of reserved attributes. Such an attribute's name must either be xmlns or begin xmlns:. These attributes, like any other XML attributes, may be provided directly or by default.

## Expected result

Valid. XML allows white space on either side of the `=` between an attribute name and its value, and `xmlns` is an attribute like any other. A tool that looks only for the spelling without spaces and adds a second `xmlns` makes the document not well-formed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i xmlns-spaces-around-equals.epub -u --advisory` | no findings; VALID | `xmlns-spaces-around-equals.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck xmlns-spaces-around-equals.epub -u` | no findings; VALID | `xmlns-spaces-around-equals.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

## Build

In `content.xhtml`, the `html` start tag has `xmlns = "http://www.w3.org/1999/xhtml"` in place of the template's `xmlns="http://www.w3.org/1999/xhtml"`.

## History

- 2026-12-18: First version.
