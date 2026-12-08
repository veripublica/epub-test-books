# An EPUB 2 stylesheet with a declaration that has no value, `font-weight : ;`

- Book: `css-declaration-no-value.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-declaration-no-value/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#919](https://github.com/veripublica/epub-test-books/issues/919)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `q1`; CSS2 `declaration`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { font-weight : ; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2. In that grammar a declaration that is not empty is a property, a colon and an expression. This one has a property and a colon but no expression, so the style sheet does not follow the grammar. In EPUB 3 a declaration with no value is dropped and the book stays valid: see css-syntax-3/consume-declaration/declaration-no-value.

## Question

`style.css` holds `p { font-weight : ; }`. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`q1`](https://www.w3.org/TR/1998/REC-CSS2-19980512/grammar.html#q1) (D.1 Grammar, the grammar that the definition above links to):

> declaration : property ':' S* expr prio? | /* empty */ ;

CSS2, [`declaration`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#declaration) (4.1.8 Declarations and properties):

> A declaration is either empty or consists of a property, followed by a colon (:), followed by a value.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet follows the grammar of CSS2. In that grammar a declaration that is not empty is a property, a colon and an expression. This one has a property and a colon but no expression, so the style sheet does not follow the grammar. In EPUB 3 a declaration with no value is dropped and the book stays valid: see `css-syntax-3/consume-declaration/declaration-no-value`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i css-declaration-no-value.epub -u --advisory` | ERROR CSS-008; INVALID | `css-declaration-no-value.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-declaration-no-value.epub -u` | ERROR CSS-008; INVALID | `css-declaration-no-value.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `p { font-weight : ; }`.

## History

- 2026-12-08: First version.
