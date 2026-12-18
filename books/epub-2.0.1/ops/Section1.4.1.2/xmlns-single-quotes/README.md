# An `html` start tag with `xmlns` in single quotes (valid)

- Book: `xmlns-single-quotes.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/xmlns-single-quotes/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epublift, after the upgrade bugs in [ePubLift/epublift#81](https://github.com/ePubLift/epublift/issues/81) (note of 2026-12-18)
- Issue: [#953](https://github.com/veripublica/epub-test-books/issues/953)
- Other clauses: XML 1.0 `sec-starttags`; Namespaces in XML 1.0 `ns-decl`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the html start tag declares its namespace as xmlns='http://www.w3.org/1999/xhtml', in single quotes. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. XML lets an attribute value stand between single or between double quotes, and xmlns is an attribute like any other. A tool that looks only for the double-quoted spelling and adds a second xmlns makes the document not well-formed.

## Question

In `content.xhtml`, the `html` start tag declares its namespace as `xmlns='http://www.w3.org/1999/xhtml'`, in single quotes. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`sec-starttags`](https://www.w3.org/TR/xml/#sec-starttags) (3.1 Start-Tags, End-Tags, and Empty-Element Tags):

> the content of the AttValue (the text between the ' or " delimiters) as the attribute value.

Namespaces in XML 1.0, Third Edition, [`ns-decl`](https://www.w3.org/TR/xml-names/#ns-decl) (3 Declaring Namespaces):

> A namespace (or more precisely, a namespace binding) is declared using a family of reserved attributes. Such an attribute's name must either be xmlns or begin xmlns:. These attributes, like any other XML attributes, may be provided directly or by default.

## Expected result

Valid. XML lets an attribute value stand between single or between double quotes, and `xmlns` is an attribute like any other. A tool that looks only for the double-quoted spelling and adds a second `xmlns` makes the document not well-formed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i xmlns-single-quotes.epub -u --advisory` | no findings; VALID | `xmlns-single-quotes.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck xmlns-single-quotes.epub -u` | no findings; VALID | `xmlns-single-quotes.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

## Build

In `content.xhtml`, the `html` start tag has `xmlns='http://www.w3.org/1999/xhtml'` in place of the template's double-quoted one.

## History

- 2026-12-18: First version.
