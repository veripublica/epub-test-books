# Inline SVG in a DTBook content document

- Book: `dtbook-inline-svg.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.5.1/dtbook-inline-svg/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1036
- Issue: [#1036](https://github.com/veripublica/epub-test-books/issues/1036)
- Other clauses: OPS 2.0.1 `Section1.4.1.1`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The DTBook book of dtbook-content-document (content.xml, application/x-dtbook+xml) gains an svg element in the SVG namespace inside its level1, after the p: the 40 by 40 gray square from svg-inline. The document's internal subset declares svg and rect with their attributes and adds svg to the DTD's externalblock hook with \<!ENTITY % externalblock "| svg">, so the document stays valid against the DTBook DTD as extended. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. The document is DTBook and holds inline SVG. Z39.86-2005 section 4.1 allows the extension ("DTB content producers may extend the base DTD by including one or more new elements or full modules for special situations"), and the DTD's own comments describe the hooks, so the DTD condition of Section 1.4.1.3 holds and only the OPS sentences make the book invalid. Without the internal subset the svg element would also fail the DTD, which gives the same verdict for a second reason. As in dtbook-content-document, the DOCTYPE names dtbook-2005-2.dtd, the version OPS 2.0.1 Section 2.4.2 requires (Z39.86-2005 section 4.1 names dtbook-2005-1.dtd). Every inline SVG set in the library uses XHTML, where OPS allows it.

## Question

The DTBook book of `dtbook-content-document` (`content.xml`, `application/x-dtbook+xml`) gains an `svg` element in the SVG namespace inside its `level1`, after the `p`: the 40 by 40 gray square from `svg-inline`. The document's internal subset declares `svg` and `rect` with their attributes and adds `svg` to the DTD's `externalblock` hook with `<!ENTITY % externalblock "| svg">`, so the document stays valid against the DTBook DTD as extended. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.5.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.5.1):

> Inline SVG is only supported within documents using the XHTML Preferred Vocabulary. It must not be used within DTBook documents.

OPS 2.0.1, [`Section1.4.1.1`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.4.1.1):

> it is a document with the MIME media type application/x-dtbook+xml which conforms to the DTB specification (http://www.niso.org/standards/resources/Z39-86-2005.html) and must not use OPS-specific content extensions such as Inline XML Islands or Inline SVG; or

## Expected result

Invalid. The document is DTBook and holds inline SVG. Z39.86-2005 section 4.1 allows the extension ("DTB content producers may extend the base DTD by including one or more new elements or full modules for special situations"), and the DTD's own comments describe the hooks, so the DTD condition of Section 1.4.1.3 holds and only the OPS sentences make the book invalid. Without the internal subset the `svg` element would also fail the DTD, which gives the same verdict for a second reason. As in `dtbook-content-document`, the DOCTYPE names `dtbook-2005-2.dtd`, the version OPS 2.0.1 Section 2.4.2 requires (Z39.86-2005 section 4.1 names `dtbook-2005-1.dtd`). Every inline SVG set in the library uses XHTML, where OPS allows it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i dtbook-inline-svg.epub -u --advisory` | ERROR SPEC-013; INVALID | `dtbook-inline-svg.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck dtbook-inline-svg.epub -u` | ERROR RSC-005; INVALID | `dtbook-inline-svg.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. epubveri reports the OPS rule: SPEC-013, inline SVG in a DTBook document.

epubcheck's reason is the DTD, not OPS: "element \"svg\" not allowed anywhere" (RSC-005). It checks DTBook with a schema of its own, which does not read the internal subset that adds `svg` to the `externalblock` hook. The verdict is the expected one, so it carries no mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.59.0 gave no finding here and called this book VALID. 0.60.0 is the first release with the fix.

## Build

`dtbook-content-document` with a 40 by 40 gray square in the SVG namespace after the `p` in `level1`. The DOCTYPE gets an internal subset that declares `svg` and `rect` with their attributes and adds `svg` to the DTD's `externalblock` hook with `<!ENTITY % externalblock "| svg">` (`DTBOOK_SVG_SUBSET` in `scripts/lib/opsvariants.py`).

## History

- 2026-12-19: First version.
