# `&nbsp;` in an EPUB 2 document with the XHTML 1.1 DOCTYPE (valid)

- Book: `entity-nbsp.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/entity-nbsp/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#895](https://github.com/veripublica/epub-test-books/issues/895)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has the XHTML 1.1 DOCTYPE and holds &nbsp;. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The DOCTYPE names the XHTML 1.1 DTD, which declares nbsp. XHTML Modularization 1.1 has the declaration in [F.1.1](https://www.w3.org/TR/xhtml-modularization/dtd_module_defs.html#a_module_XHTML_Latin_1_Character_Entities).

## Question

`content.xhtml` has the XHTML 1.1 DOCTYPE and holds `&nbsp;`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a well-formed XML document (as defined by XML 1.0); and

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

## Expected result

Valid. The DOCTYPE names the XHTML 1.1 DTD, which declares `nbsp`. XHTML Modularization 1.1 has the declaration in [F.1.1](https://www.w3.org/TR/xhtml-modularization/dtd_module_defs.html#a_module_XHTML_Latin_1_Character_Entities).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i entity-nbsp.epub -u --advisory` | no findings; VALID | `entity-nbsp.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck entity-nbsp.epub -u` | no findings; VALID | `entity-nbsp.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a paragraph with `10&nbsp;km`.

## History

- 2026-12-03: First version.
