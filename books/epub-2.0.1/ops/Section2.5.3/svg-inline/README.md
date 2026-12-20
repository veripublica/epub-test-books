# SVG inside a content document (valid)

- Book: `svg-inline.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.5.3/svg-inline/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to start the OPS 2.0.1 content document sets
- Issue: [#313](https://github.com/veripublica/epub-test-books/issues/313)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has an svg element, in the SVG namespace, inside a div. It draws a gray square. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. Inline SVG is allowed in XHTML content documents.

## Question

`content.xhtml` has an `svg` element, in the SVG namespace, inside a `div`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section2.5.3`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.3):

> The SVG root element (svg) must be considered replaced by its content in the CSS layout, so svg elements may be used anywhere XHTML img elements could be used. Other SVG elements may only be used as svg element descendants.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Valid. Inline SVG is allowed in XHTML content documents.

The document has no DOCTYPE. Section 2.1 forbids the XHTML DTD in a document with inline SVG or an XML island, and sections 2.5 and 2.6 allow both in a valid document, so for this document leaving the DOCTYPE out is the form OPS 2.0.1 asks for. Whether a document with neither may leave it out is still open in #27.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i svg-inline.epub -u --advisory` | no findings; VALID | `svg-inline.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-inline.epub -u` | no findings; VALID | `svg-inline.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40"><rect width="40" height="40" fill="gray"/></svg>` in a `div`.

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-11: First version.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book was invalid as built under OPS 2.0.1 §2.1, and both verifiers missed that (#973). The expected result, valid, is unchanged.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
