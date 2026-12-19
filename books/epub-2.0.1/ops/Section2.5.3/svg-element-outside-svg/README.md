# An SVG `rect` outside an `svg` element

- Book: `svg-element-outside-svg.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.5.3/svg-element-outside-svg/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: the maintainer, to start the OPS 2.0.1 content document sets
- Issue: [#314](https://github.com/veripublica/epub-test-books/issues/314)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has an SVG rect element directly inside an XHTML div, with no svg element around it. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. SVG elements other than `svg` must be inside an `svg` element.

## Question

`content.xhtml` has an SVG `rect` element directly inside an XHTML `div`, with no `svg` around it. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.5.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.3):

> Other SVG elements may only be used as svg element descendants.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Invalid. SVG elements other than `svg` must be inside an `svg` element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i svg-element-outside-svg.epub -u --advisory` | ERROR RSC-005; INVALID | `svg-element-outside-svg.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-element-outside-svg.epub -u` | ERROR RSC-005; INVALID | `svg-element-outside-svg.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<rect xmlns="http://www.w3.org/2000/svg" width="40" height="40" fill="gray"/>` in a `div`.

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-11: First version.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book showed a second defect under OPS 2.0.1 §2.1 next to the one it was built for (#973). The expected result is unchanged.
