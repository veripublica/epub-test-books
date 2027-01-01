# An EPUB 2 stylesheet with an `@namespace` rule

- Book: `css-at-namespace.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-at-namespace/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, in its review of the EPUB 2 Appendix D sets ([#928](https://github.com/veripublica/epub-test-books/issues/928)–[#930](https://github.com/veripublica/epub-test-books/issues/930))
- Issue: [#947](https://github.com/veripublica/epub-test-books/issues/947)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `q1`; OPS 2.0.1 `Section1.3.5`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css begins with @namespace h "http://www.w3.org/1999/xhtml";, the line calibre writes, and uses the prefix h nowhere. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2 and holds only at-rules that CSS2 defines. The grammar's style sheet holds rule sets and the at-rules @charset, @import, @media, @page and @font-face. @namespace came later, in CSS Namespaces 3, and is not one of them. That the prefix is never used does not matter: the rule itself is outside the grammar. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. In EPUB 3, @namespace is part of CSS and the book would be valid.

## Question

`style.css` begins with `@namespace h "http://www.w3.org/1999/xhtml";`, the line calibre writes, and uses the prefix `h` nowhere. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`q1`](https://www.w3.org/TR/1998/REC-CSS2-19980512/grammar.html#q1) (D.1 Grammar, the grammar that the definition above links to):

> stylesheet : [ CHARSET_SYM S* STRING S* ';' ]? [S|CDO|CDC]* [ import [S|CDO|CDC]* ]* [ [ ruleset | media | page | font_face ] [S|CDO|CDC]* ]* ;

OPS 2.0.1, [`Section1.3.5`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.5):

> Reading Systems must perform XML-namespace handling while processing style sheets.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2 and holds only at-rules that CSS2 defines. The grammar's style sheet holds rule sets and the at-rules `@charset`, `@import`, `@media`, `@page` and `@font-face`. `@namespace` came later, in CSS Namespaces 3, and is not one of them. That the prefix is never used does not matter: the rule itself is outside the grammar. CSS2's rules for parsing errors do not make the style sheet valid. They tell a user agent what to ignore in an illegal style sheet, so that a reader written for CSS2 can skip what later CSS adds. In EPUB 3, `@namespace` is part of CSS and the book would be valid.

OPS 2.0.1 also says that reading systems "must perform XML-namespace handling while processing style sheets". That sentence tells a reading system what to do. It does not add `@namespace` to the CSS an author may write, and it names no syntax for namespaces.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i css-at-namespace.epub -u --advisory` | ERROR CSS-008; INVALID | `css-at-namespace.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-at-namespace.epub -u` | no findings; VALID | `css-at-namespace.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it accepts the `@namespace` rule.

- **epubcheck: missed.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

epubveri 0.57.0 gave no finding here and called this book VALID. 0.58.0 is the first release with the fix.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `@namespace h "http://www.w3.org/1999/xhtml";` and then `p { margin: 0; }`.

## History

- 2026-12-09: First version.
- 2026-12-09: Re-measured with epubveri 0.58.0, which reports the `@namespace` rule as CSS-008; its missed mark is gone.
