# An EPUB 2 stylesheet with a comment inside a selector (valid)

- Book: `css-comment-in-selector.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-comment-in-selector/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#921](https://github.com/veripublica/epub-test-books/issues/921)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`; CSS2 `tokenization`; CSS2 `comments`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds .a/*note "0"*/ { margin: 0; }. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Valid. The comment stands between the class name a and the space before {, which is a place between tokens, so CSS2 allows it. What the comment holds, here a quoted 0, has no effect: it is not a string. Without the comment the rule is .a { margin: 0; }, which follows the grammar of CSS2. The same comment in EPUB 3: see css-syntax-3/consume-comment/comment-in-selector.

## Question

`style.css` holds `.a/*note "0"*/ { margin: 0; }`. Does a validator accept the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2. Furthermore, it must contain only at-rules, property names, and property values defined in this specification.

CSS2, [`tokenization`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#tokenization) (4.1.1 Tokenization):

> COMMENT tokens do not occur in the grammar (to keep it readable), but any number of these tokens may appear anywhere between other tokens.

CSS2, [`comments`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#comments) (4.1.9 Comments):

> Comments begin with the characters "/*" and end with the characters "*/". They may occur anywhere between tokens, and their contents have no influence on the rendering.

## Expected result

Valid. The comment stands between the class name `a` and the space before `{`, which is a place between tokens, so CSS2 allows it. What the comment holds, here a quoted `0`, has no effect: it is not a string. Without the comment the rule is `.a { margin: 0; }`, which follows the grammar of CSS2. The same comment in EPUB 3: see `css-syntax-3/consume-comment/comment-in-selector`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i css-comment-in-selector.epub -u --advisory` | no findings; VALID | `css-comment-in-selector.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-comment-in-selector.epub -u` | ERROR CSS-008; INVALID | `css-comment-in-selector.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the comment as an error (CSS-008).

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `.a/*note "0"*/ { margin: 0; }`. The paragraph in `content.xhtml` has `class="a"`.

## History

- 2026-12-08: First version.
