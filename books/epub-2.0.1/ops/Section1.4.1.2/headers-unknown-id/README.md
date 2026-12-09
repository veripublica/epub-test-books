# A table cell whose `headers` names an `id` that does not exist

- Book: `headers-unknown-id.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/headers-unknown-id/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#728](https://github.com/veripublica/epub-test-books/issues/728)
- Other clauses: XML 1.0 `idref`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a td has headers="zz", and no element has that id. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The value of headers must be the id of an element in the document, and no element has id="zz".

## Question

In `content.xhtml`, a `td` has `headers="zz"`, and no element has that `id`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

The schema in Appendix A validates XHTML against the XHTML 1.1 DTD, which declares `headers` on `td` as `IDREFS`. XHTML Modularization 1.1 gives the same type in its [`s_tablemodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_tablemodule) (5.6. Table Modules).

XML 1.0, Fifth Edition, [`idref`](https://www.w3.org/TR/xml/#idref) (3.3.1 Attribute Types):

> Values of type IDREF MUST match the Name production, and values of type IDREFS MUST match Names; each Name MUST match the value of an ID attribute on some element in the XML document; i.e. IDREF values MUST match the value of some ID attribute.

## Expected result

Invalid. The value of `headers` must be the `id` of an element in the document, and no element has `id="zz"`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i headers-unknown-id.epub -u --advisory` | ERROR RSC-005; INVALID | `headers-unknown-id.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck headers-unknown-id.epub -u` | no findings; VALID | `headers-unknown-id.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** [w3c/epubcheck#1795](https://github.com/w3c/epubcheck/issues/1795).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<table><tr><th id="year">Year</th></tr><tr><td headers="zz">1900</td></tr></table>`.

## History

- 2026-12-03: First version.
