# `&nbsp;` in an EPUB 3 document

- Book: `entity-nbsp.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/resources/sec-xml-constraints/entity-nbsp/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#900](https://github.com/veripublica/epub-test-books/issues/900)
- Other clauses: XML 1.0 `wf-entdeclared`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has \<!DOCTYPE html> and holds &nbsp;. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. \<!DOCTYPE html> names no DTD and declares nothing, and XML itself has only amp, lt, gt, apos and quot. The document is not well-formed. &#160; gives the same character.

## Question

`content.xhtml` has `<!DOCTYPE html>` and holds `&nbsp;`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xml-constraints`](https://www.w3.org/TR/epub-33/#sec-xml-constraints):

> MUST be a conformant XML 1.0 Document as defined in Conformance of Documents [xml-names].

XML 1.0, Fifth Edition, [`wf-entdeclared`](https://www.w3.org/TR/xml/#wf-entdeclared) (4.1 Character and Entity References):

> In a document without any DTD, a document with only an internal DTD subset which contains no parameter entity references, or a document with " standalone='yes' ", for an entity reference that does not occur within the external subset or a parameter entity, the Name given in the entity reference MUST match that in an entity declaration that does not occur within the external subset or a parameter entity, except that well-formed documents need not declare any of the following entities: amp, lt, gt, apos, quot.

## Expected result

Invalid. `<!DOCTYPE html>` names no DTD and declares nothing, and XML itself has only `amp`, `lt`, `gt`, `apos` and `quot`. The document is not well-formed. `&#160;` gives the same character.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i entity-nbsp.epub -u --advisory` | FATAL RSC-016; INVALID | `entity-nbsp.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck entity-nbsp.epub -u` | FATAL RSC-016; INVALID | `entity-nbsp.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `10&nbsp;km`.

## History

- 2026-12-03: First version.
