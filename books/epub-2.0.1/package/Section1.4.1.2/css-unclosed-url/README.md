# An EPUB 2 stylesheet with a `url(` that is never closed

- Book: `css-unclosed-url.epub`, built from the EPUB 2 template
- Built by: `scripts/epub-2.0.1/package/Section1.4.1.2/css-unclosed-url/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the shapes its 0.53.0 release deals with that had no book here
- Issue: [#743](https://github.com/veripublica/epub-test-books/issues/743)
- Other clauses: OPS 2.0.1 `Section1.3.7`; CSS2 `valid-style-sheet`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds @import url(more.css, with no ) before the end of the file. Everything else is the EPUB 2 template, which raises no finding.

Expected result: Invalid. A text/css file must conform to CSS 2.0, and a valid CSS2 style sheet follows its grammar. This URI has no ), so it does not follow the grammar. The later CSS 2.1 tells reading systems to close what is open at the end of a style sheet, but OPS 2.0.1 names CSS2, which has no such rule. In EPUB 3 a CSS parse error does not make a book invalid: see css-syntax-3/consume-comment/unclosed-comment.

## Question

`style.css` holds `@import url(more.css`, with no `)` before the end of the file. Does a validator reject the book?

## Clause

OPF 2.0.1, [`Section1.4.1.2`](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section1.4.1.2):

> each file whose manifest entry identifies it as being in one of the OPS Core Media Types conforms as defined for those MIME media types; and

OPS 2.0.1, [`Section1.3.7`](https://idpf.org/epub/20/spec/OPS_2.0.1_draft.htm#Section1.3.7):

> | text/css | CSS 2.0 | Used for OPS CSS-subset style sheets |

CSS2, [`valid-style-sheet`](https://www.w3.org/TR/1998/REC-CSS2-19980512/conform.html#valid-style-sheet) (3.1 Definitions; Recommendation, 12 May 1998, the edition OPS 2.0.1 names):

> A valid CSS2 style sheet must be written according to the grammar of CSS2.

CSS2, [`value-def-uri`](https://www.w3.org/TR/1998/REC-CSS2-19980512/syndata.html#value-def-uri) (4.3.4 URL + URN = URI):

> The format of a URI value is 'url(' followed by optional whitespace followed by an optional single quote (') or double quote (") character followed by the URI itself, followed by an optional single quote (') or double quote (") character followed by optional whitespace followed by ')'.

## Expected result

Invalid. A `text/css` file must conform to CSS 2.0, and a valid CSS2 style sheet follows its grammar. This URI has no `)`, so it does not follow the grammar. The later CSS 2.1 tells reading systems to close what is open at the end of a style sheet, but OPS 2.0.1 names CSS2, which has no such rule. In EPUB 3 a CSS parse error does not make a book invalid: see `css-syntax-3/consume-comment/unclosed-comment`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.53.0 | `epubveri -i css-unclosed-url.epub -u --advisory` | ERROR CSS-008; INVALID | `css-unclosed-url.epubveri-0.53.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-unclosed-url.epub -u` | ERROR CSS-008, ERROR CSS-008; INVALID | `css-unclosed-url.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report different messages but reach the same verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 2 template, with `style.css` linked from `content.xhtml`. `style.css` holds `@import url(more.css` and nothing else. `more.css` is in the manifest.

## History

- 2026-12-03: First version.
