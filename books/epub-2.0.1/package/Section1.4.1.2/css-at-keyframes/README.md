# An EPUB 2 stylesheet with an `@keyframes` rule

- Book: `css-at-keyframes.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-at-keyframes/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, after epubveri's review of the shapes from the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#929](https://github.com/veripublica/epub-test-books/issues/929)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `q1`; CSS2 `parsing-errors`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds @keyframes slide { from { margin-left: 0; } to { margin-left: 1em; } }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2 and holds only at-rules that CSS2 defines. The grammar's style sheet holds rule sets and the at-rules @charset, @import, @media, @page and @font-face. @keyframes came later, in CSS Animations 1, and is not one of them. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. CSS2's own example calls an unknown at-rule "not part of CSS2". In EPUB 3, @keyframes is part of CSS and the book would be valid.

## Question

`style.css` holds `@keyframes slide { from { margin-left: 0; } to { margin-left: 1em; } }`. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`q1`](https://www.w3.org/TR/1998/REC-CSS2-19980512/grammar.html#q1) (D.1 Grammar, the grammar that the definition above links to):

> stylesheet : [ CHARSET_SYM S* STRING S* ';' ]? [S|CDO|CDC]* [ import [S|CDO|CDC]* ]* [ [ ruleset | media | page | font_face ] [S|CDO|CDC]* ]* ;

CSS2, [`parsing-errors`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#parsing-errors) (4.2 Rules for handling parsing errors):

> In some cases, user agents must ignore part of an illegal style sheet.

> The '@three-dee' at-rule is not part of CSS2. Therefore, the whole at-rule (up to, and including, the third right curly brace) is ignored.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2 and holds only at-rules that CSS2 defines. The grammar's style sheet holds rule sets and the at-rules `@charset`, `@import`, `@media`, `@page` and `@font-face`. `@keyframes` came later, in CSS Animations 1, and is not one of them. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. CSS2's own example calls an unknown at-rule "not part of CSS2". In EPUB 3, `@keyframes` is part of CSS and the book would be valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i css-at-keyframes.epub -u --advisory` | no findings; VALID | `css-at-keyframes.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-at-keyframes.epub -u` | no findings; VALID | `css-at-keyframes.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both accept the `@keyframes` rule.

- **epubveri: missed.** No upstream issue. It reads an at-rule that CSS2 does not know by the core syntax of CSS2 section 4.1.1, which takes any at-keyword with a block, and reports nothing; it has said it will follow the maintainer's decision.
- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `@keyframes slide { from { margin-left: 0; } to { margin-left: 1em; } }`.

## History

- 2026-12-09: First version.
