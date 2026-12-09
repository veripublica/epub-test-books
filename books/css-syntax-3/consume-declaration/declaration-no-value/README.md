# A declaration with no value, `font-weight : ;` (valid)

- Book: `declaration-no-value.epub`, built from the EPUB 3 template
- Built by: `scripts/css-syntax-3/consume-declaration/declaration-no-value/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#922](https://github.com/veripublica/epub-test-books/issues/922)
- Other clauses: EPUB 3.3 `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { font-weight : ; }. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. CSS Syntax makes a declaration named font-weight with an empty value. An empty value does not match the grammar of font-weight, so the declaration is not valid and the parser drops it. EPUB 3.3 asks nothing of a style sheet's syntax: it forbids only direction and unicode-bidi, and asks for UTF-8 or UTF-16. EPUB 2 differs, because OPS 2.0.1 asks for a valid CSS2 style sheet: see epub-2.0.1/package/Section1.4.1.2/css-declaration-no-value.

## Question

`style.css` holds `p { font-weight : ; }`. Does a validator accept the book?

## Clause

CSS Syntax Level 3, [`consume-declaration`](https://www.w3.org/TR/css-syntax-3/#consume-declaration) (5.5.6 Consume a declaration; Candidate Recommendation Draft, 1 October 2026):

> Consume a list of component values from input, with nested, and with <semicolon-token> as the stop token, and set decl's value to the result.

> If decl is valid in the current context, return it; otherwise return nothing.

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> A CSS style sheet: […] MAY include any CSS properties, with the following exceptions:

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

> MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Valid. CSS Syntax makes a declaration named `font-weight` with an empty value. An empty value does not match the grammar of `font-weight`, so the declaration is not valid and the parser drops it. EPUB 3.3 asks nothing of a style sheet's syntax: it forbids only `direction` and `unicode-bidi`, and asks for UTF-8 or UTF-16. EPUB 2 differs, because OPS 2.0.1 asks for a valid CSS2 style sheet: see `epub-2.0.1/package/Section1.4.1.2/css-declaration-no-value`.

CSS result: One rule, `p { }`, with no declarations. The parser drops `font-weight`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i declaration-no-value.epub -u --advisory` | no findings; VALID | `declaration-no-value.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck declaration-no-value.epub -u` | ERROR CSS-008; INVALID | `declaration-no-value.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the declaration with no value as an error (CSS-008).

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" type="text/css" href="style.css"/>` in the head of `content.xhtml` and `OEBPS/style.css` (`text/css`) in the manifest. `style.css` holds `p { font-weight : ; }`, in UTF-8.

## History

- 2026-12-08: First version.
