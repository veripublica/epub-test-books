# The CSS `direction` property written in upper case, `DIRECTION`

- Book: `css-direction-uppercase.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-css-req/css-direction-uppercase/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #981
- Issue: [#981](https://github.com/veripublica/epub-test-books/issues/981)
- Other clauses: CSS Syntax Level 3 `style-rules`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p { DIRECTION: rtl; }, the property name in upper case. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Property names are ASCII case-insensitive, so DIRECTION is the direction property, and rtl is one of its values.

## Question

`style.css` holds `p { DIRECTION: rtl; }`, the property name in upper case. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

CSS Syntax Level 3, [`style-rules`](https://www.w3.org/TR/css-syntax-3/#style-rules) (8.1 Style rules; Candidate Recommendation Draft, 1 October 2026):

> Unless otherwise specified, property names are ASCII case-insensitive.

## Expected result

Invalid. Property names are ASCII case-insensitive, so `DIRECTION` is the `direction` property, and `rtl` is one of its values.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i css-direction-uppercase.epub -u --advisory` | ERROR CSS-001; INVALID | `css-direction-uppercase.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck css-direction-uppercase.epub -u` | ERROR CSS-001; INVALID | `css-direction-uppercase.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`OEBPS/style.css` is added with `p { DIRECTION: rtl; }`, and `content.xhtml` links to it, as in `css-direction`.

## History

- 2026-12-19: First version.
