# An EPUB 2 link with a `target` attribute

- Book: `target-attribute.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/target-attribute/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the EPUB 2 rules new in its 0.54.0
- Issue: [#757](https://github.com/veripublica/epub-test-books/issues/757)
- Other clauses: XHTML Modularization 1.1 `s_targetmodule`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a link has target="_blank". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. target belongs to the Target module, which is not among the XHTML modules OPS 2.0.1 lists in section 2.2.1. XHTML 1.1's own [list of modules](https://www.w3.org/TR/xhtml11/doctype.html#s_doctype) does not have it either, so a document that uses it is not valid to the XHTML 1.1 DTD.

## Question

In `content.xhtml`, a link has `target="_blank"`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> all XHTML elements and attributes not contained in an Inline XML Island are drawn from the XHTML subset identified in this document.

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

XHTML Modularization 1.1, [`s_targetmodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_targetmodule) (5.12. Target Module):

> This module adds the target attribute to the area and link defining elements.

## Expected result

Invalid. `target` belongs to the Target module, which is not among the XHTML modules OPS 2.0.1 lists in section 2.2.1. XHTML 1.1's own [list of modules](https://www.w3.org/TR/xhtml11/doctype.html#s_doctype) does not have it either, so a document that uses it is not valid to the XHTML 1.1 DTD.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i target-attribute.epub -u --advisory` | ERROR RSC-005; INVALID | `target-attribute.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck target-attribute.epub -u` | no findings; VALID | `target-attribute.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds a link to `about.xhtml` with `target="_blank"`.

## History

- 2026-12-03: First version.
