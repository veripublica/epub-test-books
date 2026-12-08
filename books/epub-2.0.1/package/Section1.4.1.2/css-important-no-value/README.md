# An EPUB 2 stylesheet with `!important` and no value, `color: !important`

- Book: `css-important-no-value.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-important-no-value/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#920](https://github.com/veripublica/epub-test-books/issues/920)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `q1`; CSS2 `important-rules`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { color: !important; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2. In that grammar !important is prio, which comes after the expression, and the expression is not optional. color: !important has no expression, so it does not follow the grammar. The definition also asks for property values defined in CSS2, and color has no empty value. The core syntax in CSS2 section 4.1.1 is looser: there, ! and important are two tokens and could count as a value. But the definition of a valid style sheet links to the grammar in Appendix D, not to the core syntax.

## Question

`style.css` holds `p { color: !important; }`. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`q1`](https://www.w3.org/TR/1998/REC-CSS2-19980512/grammar.html#q1) (D.1 Grammar, the grammar that the definition above links to):

> declaration : property ':' S* expr prio? | /* empty */ ;

> prio : IMPORTANT_SYM S* ;

CSS2, [`important-rules`](https://www.w3.org/TR/1998/REC-CSS2-19980512/cascade.html#important-rules) (6.4.2 !important rules):

> an "!important" declaration (the keywords "!" and "important" follow the declaration) takes precedence over a normal declaration.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2. In that grammar `!important` is `prio`, which comes after the expression, and the expression is not optional. `color: !important` has no expression, so it does not follow the grammar. The definition also asks for property values defined in CSS2, and `color` has no empty value. The core syntax in CSS2 section 4.1.1 is looser: there, `!` and `important` are two tokens and could count as a value. But the definition of a valid style sheet links to the grammar in Appendix D, not to the core syntax.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i css-important-no-value.epub -u --advisory` | ERROR CSS-008; INVALID | `css-important-no-value.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-important-no-value.epub -u` | ERROR CSS-008; INVALID | `css-important-no-value.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `p { color: !important; }`.

## History

- 2026-12-08: First version.
