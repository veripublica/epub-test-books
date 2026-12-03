# An `html` start tag with the same `xmlns` twice

- Book: `xmlns-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/xmlns-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#732](https://github.com/veripublica/epub-test-books/issues/732)
- Other clauses: XML 1.0 `uniqattspec`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, the html start tag has xmlns="http://www.w3.org/1999/xhtml" twice. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. An attribute may appear once in a start tag, and xmlns is an attribute. That the two values are the same does not matter. The document is not well-formed XML.

## Question

In `content.xhtml`, the `html` start tag has `xmlns="http://www.w3.org/1999/xhtml"` twice. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`uniqattspec`](https://www.w3.org/TR/xml/#uniqattspec) (3.1 Start-Tags, End-Tags, and Empty-Element Tags):

> An attribute name MUST NOT appear more than once in the same start-tag or empty-element tag.

## Expected result

Invalid. An attribute may appear once in a start tag, and `xmlns` is an attribute. That the two values are the same does not matter. The document is not well-formed XML.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.53.0 | `epubveri -i xmlns-twice.epub -u --advisory` | FATAL RSC-016; INVALID | `xmlns-twice.epubveri-0.53.0.txt` |
| epubcheck 5.4.0 | `epubcheck xmlns-twice.epub -u` | FATAL RSC-016; INVALID | `xmlns-twice.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `content.xhtml`, the `html` start tag has a second `xmlns="http://www.w3.org/1999/xhtml"`.

## History

- 2026-12-03: First version.
