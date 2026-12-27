# A `style` element with a property CSS2 does not define, `column-count: 2`

- Book: `style-element-property-not-css2.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/ops/Section2.3.8/style-element-property-not-css2/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, before its release of the EPUB 2 CSS2 grammar findings (note of 2026-12-09)
- Issue: [#949](https://github.com/veripublica/epub-test-books/issues/949)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The head of content.xhtml has \<style type="text/css">p { column-count: 2; }\</style>. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A style element in an OPS document names its language with type, and text/css is CSS 2.0 in OPS. The style sheet inside it is held to CSS2 as a linked text/css file is, and a valid CSS2 style sheet holds only property names that CSS2 defines. column-count came later, in CSS Multi-column Layout 1. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. The same rule in a linked text/css file is the set epub-2.0.1/package/Section1.4.1.2/css-property-not-css2.

## Question

The head of `content.xhtml` has `<style type="text/css">p { column-count: 2; }</style>`. Does a validator reject it?

## Clause

OPS 2.0.1, [`Section2.3.8`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section2.3.8):

> The type attribute of the style element is required (per XHTML 1.1 requirements) and must be given the value of text/css or the deprecated text/x-oeb1-css.

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

## Expected result

Invalid. A `style` element in an OPS document names its language with `type`, and `text/css` is CSS 2.0 in OPS. The style sheet inside it is held to CSS2 as a linked `text/css` file is, and a valid CSS2 style sheet holds only property names that CSS2 defines. `column-count` came later, in CSS Multi-column Layout 1. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. The same rule in a linked `text/css` file is the set `epub-2.0.1/package/Section1.4.1.2/css-property-not-css2`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i style-element-property-not-css2.epub -u --advisory` | ERROR CSS-008; INVALID | `style-element-property-not-css2.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-element-property-not-css2.epub -u` | no findings; VALID | `style-element-property-not-css2.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it accepts `column-count` in the `style` element.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.57.0 gave no finding here and called this book VALID. 0.58.0 is the first release with the fix.

## Build

The EPUB 2 template, with `<style type="text/css">p { column-count: 2; }</style>` in the head of `content.xhtml`.

## History

- 2026-12-09: First version.
- 2026-12-09: Re-measured with epubveri 0.58.0, which reports `column-count` in the `style` element as CSS-008; its missed mark is gone.
