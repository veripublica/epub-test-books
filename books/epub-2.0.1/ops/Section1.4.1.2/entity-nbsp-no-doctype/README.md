# `&nbsp;` in an EPUB 2 document without a DOCTYPE

- Book: `entity-nbsp-no-doctype.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/entity-nbsp-no-doctype/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#896](https://github.com/veripublica/epub-test-books/issues/896)
- Other clauses: XML 1.0 `wf-entdeclared`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has no DOCTYPE and holds &nbsp;. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. Without a DTD nothing declares nbsp, and XML itself has only amp, lt, gt, apos and quot. The document is not well-formed.

## Question

`content.xhtml` has no DOCTYPE and holds `&nbsp;`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

XML 1.0, Fifth Edition, [`wf-entdeclared`](https://www.w3.org/TR/xml/#wf-entdeclared) (4.1 Character and Entity References):

> In a document without any DTD, a document with only an internal DTD subset which contains no parameter entity references, or a document with " standalone='yes' ", for an entity reference that does not occur within the external subset or a parameter entity, the Name given in the entity reference MUST match that in an entity declaration that does not occur within the external subset or a parameter entity, except that well-formed documents need not declare any of the following entities: amp, lt, gt, apos, quot.

## Expected result

Invalid. Without a DTD nothing declares `nbsp`, and XML itself has only `amp`, `lt`, `gt`, `apos` and `quot`. The document is not well-formed.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i entity-nbsp-no-doctype.epub -u --advisory` | FATAL RSC-016; INVALID | `entity-nbsp-no-doctype.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck entity-nbsp-no-doctype.epub -u` | FATAL RSC-016; INVALID | `entity-nbsp-no-doctype.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The DOCTYPE is removed from `content.xhtml`, which holds a paragraph with `10&nbsp;km`.

## History

- 2026-12-03: First version.
