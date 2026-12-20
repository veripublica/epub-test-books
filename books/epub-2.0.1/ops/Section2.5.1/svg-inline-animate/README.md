# SVG animation inside a content document

- Book: `svg-inline-animate.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.5.1/svg-inline-animate/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: the maintainer, for the OPS 2.0.1 content document sets; parked on 2026-11-11 while both verifiers missed it, shipped after epubveri reports it
- Issue: [#616](https://github.com/veripublica/epub-test-books/issues/616)
- Other clauses: OPS 2.0.1 `Section2.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has an svg element, in the SVG namespace, whose gray square holds an animate element. content.xhtml has no DOCTYPE, since OPS 2.0.1 does not allow a document with inline SVG or an XML island to reference the XHTML DTD. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. SVG animation must not be used in OPS content, and animate is an SVG animation element.

## Question

In `content.xhtml`, an inline `svg` holds a `rect` with an `animate` element. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.5.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.1):

> The only exception is that since OPS is not targeting interactive content. SVG animation and scripting features are not supported and must not be used by publication authors; a Reading System should not render such content.

content.xhtml has no DOCTYPE because of OPS 2.0.1, [`Section2.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.1):

> As with any DTD referenced from the DOCTYPE declaration, OPS XHTML Content Documents must not reference the XHTML DTD unless such documents are valid with respect to that DTD (i.e. it does not include Inline XML Islands or inline SVG).

## Expected result

Invalid. SVG animation must not be used in OPS content, and `animate` is an SVG animation element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i svg-inline-animate.epub -u --advisory` | ERROR RSC-005; INVALID | `svg-inline-animate.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck svg-inline-animate.epub -u` | no findings; VALID | `svg-inline-animate.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** [w3c/epubcheck#1780](https://github.com/w3c/epubcheck/issues/1780).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds, in a `div`, `<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40"><rect width="40" height="40" fill="gray"><animate attributeName="x" from="0" to="10" dur="1s"/></rect></svg>`.

`content.xhtml` has no DOCTYPE (`without_doctype()` in `scripts/lib/opsvariants.py`): OPS 2.0.1 §2.1 forbids the XHTML DTD in a document with inline SVG or an XML island.

## History

- 2026-11-11: First version, parked.
- 2026-11-15: Measured on epubveri 0.43.0 and added to the library.
- 2026-12-19: The XHTML 1.1 DOCTYPE is taken out of `content.xhtml`. With it, the book showed a second defect under OPS 2.0.1 §2.1 next to the one it was built for (#973). The expected result is unchanged.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
