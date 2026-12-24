# A `style` attribute with a property CSS2 does not define, `column-count: 2` (valid)

- Book: `style-attribute-property-not-css2.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section1.3.5/style-attribute-property-not-css2/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Deprecated: style attribute
- Asked for by: epubveri, before its release of the EPUB 2 CSS2 grammar findings (note of 2026-12-09)
- Issue: [#950](https://github.com/veripublica/epub-test-books/issues/950)
- Other clauses: OPS 2.0.1 `Section3.0`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

A p element in content.xhtml has style="column-count: 2". Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. OPS supports the style attribute and holds it to CSS2's syntax, which column-count: 2 follows. No clause gives the attribute's contents a CSS level. A linked file and a style element are held to CSS 2.0 through the media type text/css, and the attribute has no media type. So a property from later CSS is not an error here, though the same property is in a style sheet (css-property-not-css2, style-element-property-not-css2).

## Question

A `p` element in `content.xhtml` has `style="column-count: 2"`. Does a validator accept it?

## Clause

OPS 2.0.1, [`Section1.3.5`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.5):

> This specification supports the style attribute (though deprecated), the style element, and externally linked style sheets.

OPS 2.0.1, [`Section3.0`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section3.0):

> Where there are differences in the syntax specified by CSS1 and CSS2, OPS style sheets follow the CSS2 syntax.

## Expected result

Valid. OPS supports the style attribute and holds it to CSS2's syntax, which `column-count: 2` follows. No clause gives the attribute's contents a CSS level. A linked file and a `style` element are held to CSS 2.0 through the media type `text/css`, and the attribute has no media type. So a property from later CSS is not an error here, though the same property is in a style sheet (`css-property-not-css2`, `style-element-property-not-css2`).

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i style-attribute-property-not-css2.epub -u --advisory` | no findings; VALID | `style-attribute-property-not-css2.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-attribute-property-not-css2.epub -u` | no findings; VALID | `style-attribute-property-not-css2.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `<p style="column-count: 2">` in `content.xhtml`.

## History

- 2026-12-09: First version.
