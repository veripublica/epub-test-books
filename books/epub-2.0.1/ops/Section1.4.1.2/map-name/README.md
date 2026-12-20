# An EPUB 2 `map` with `name`

- Book: `map-name.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.4.1.2/map-name/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#885](https://github.com/veripublica/epub-test-books/issues/885)
- Other clauses: XHTML Modularization 1.1 `s_imapmodule`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a map has both id="map" and name="map". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. XHTML 1.1 has no name on map.

## Question

In `content.xhtml`, a `map` has both `id="map"` and `name="map"`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.2):

> A conformant XHTML Content Document must meet these conditions:

> it is a valid XML document according to the NVDL schema interaction provided in Appendix A; and

XHTML Modularization 1.1, [`s_imapmodule`](https://www.w3.org/TR/xhtml-modularization/abstract_modules.html#s_imapmodule) (5.8. Client-side Image Map Module):

> I18N, Events, class (CDATA), id* (ID), title (CDATA)

XHTML 1.1, [`a_changes`](https://www.w3.org/TR/xhtml11/changes.html#a_changes) (A. Changes from XHTML 1.0 Strict):

> On the a and map elements, the name attribute has been removed in favor of the id attribute (as defined in [XHTMLMOD]).

## Expected result

Invalid. XHTML 1.1 has no `name` on `map`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i map-name.epub -u --advisory` | ERROR RSC-005; INVALID | `map-name.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck map-name.epub -u` | ERROR RSC-005; INVALID | `map-name.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` shows a generated gray JPEG and holds `<map id="map" name="map"><area shape="rect" coords="0,0,8,8" href="about.xhtml" alt="About this book"/></map>`.

## History

- 2026-12-03: First version.
- 2026-12-19: The accessibility summary names the book's non-text content; it had described a text-only book (#978). The expected result is unchanged.
