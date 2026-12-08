# An EPUB 2 stylesheet with a property CSS2 does not define, `column-count: 2`

- Book: `css-property-not-css2.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-property-not-css2/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, after epubveri's review of the shapes from the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#930](https://github.com/veripublica/epub-test-books/issues/930)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `parsing-errors`; OPS 2.0.1 `Section1.3.5`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { column-count: 2; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet holds only property names that CSS2 defines. column-count came later, in CSS Multi-column Layout 1, so CSS2 does not define it. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. OPS 2.0.1 lets a reading system support properties beyond its required subset, which is a part of CSS2, and asks it to degrade the rest "per the CSS 2.0 specification", that is, to ignore them. That sentence is about reading systems, not about what a valid style sheet holds. In EPUB 3, column-count is part of CSS and the book would be valid.

## Question

`style.css` holds `p { column-count: 2; }`. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`parsing-errors`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#parsing-errors) (4.2 Rules for handling parsing errors):

> In some cases, user agents must ignore part of an illegal style sheet.

> Unknown properties. User agents must ignore a declaration with an unknown property.

OPS 2.0.1, [`Section1.3.5`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.5):

> A Reading System may support CSS properties beyond the OPS CSS 2.0 required subset, however, any unsupported properties must be gracefully degraded per the CSS 2.0 specification.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet holds only property names that CSS2 defines. `column-count` came later, in CSS Multi-column Layout 1, so CSS2 does not define it. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. OPS 2.0.1 lets a reading system support properties beyond its required subset, which is a part of CSS2, and asks it to degrade the rest "per the CSS 2.0 specification", that is, to ignore them. That sentence is about reading systems, not about what a valid style sheet holds. In EPUB 3, `column-count` is part of CSS and the book would be valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i css-property-not-css2.epub -u --advisory` | no findings; VALID | `css-property-not-css2.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-property-not-css2.epub -u` | no findings; VALID | `css-property-not-css2.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both accept the `column-count` property.

- **epubveri: missed.** No upstream issue. It reports no property that current CSS defines, in EPUB 2 too, reading OPS 2.0.1's sentence on properties beyond the required subset as allowing them; it has said it will follow the maintainer's decision.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `p { column-count: 2; }`.

## History

- 2026-12-09: First version.
