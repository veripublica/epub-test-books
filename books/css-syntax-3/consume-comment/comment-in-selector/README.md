# A comment inside a selector (valid)

- Book: `comment-in-selector.epub`, built from the EPUB 3 template
- Built by: `scripts/css-syntax-3/consume-comment/comment-in-selector/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#923](https://github.com/veripublica/epub-test-books/issues/923)
- Other clauses: EPUB 3.3 `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds .a/*note "0"*/ { margin: 0; }. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The tokenizer consumes the comment and makes no token of it, so the quoted 0 inside is not a string. The selector is .a, and the rule is kept. The same comment in EPUB 2: see epub-2.0.1/package/Section1.4.1.2/css-comment-in-selector.

## Question

`style.css` holds `.a/*note "0"*/ { margin: 0; }`. Does a validator accept the book?

## Clause

CSS Syntax Level 3, [`consume-comment`](https://www.w3.org/TR/css-syntax-3/#consume-comment) (4.3.2 Consume comments; Candidate Recommendation Draft, 1 October 2026):

> If the next two input code point are U+002F SOLIDUS (/) followed by a U+002A ASTERISK (*), consume them and all following code points up to and including the first U+002A ASTERISK (*) followed by a U+002F SOLIDUS (/), or up to an EOF code point.

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> A CSS style sheet: […] MAY include any CSS properties, with the following exceptions:

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

> MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Valid. The tokenizer consumes the comment and makes no token of it, so the quoted `0` inside is not a string. The selector is `.a`, and the rule is kept. The same comment in EPUB 2: see `epub-2.0.1/package/Section1.4.1.2/css-comment-in-selector`.

CSS result: One rule, `.a { margin: 0; }`. The comment produces no token.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.56.0 | `epubveri -i comment-in-selector.epub -u --advisory` | no findings; VALID | `comment-in-selector.epubveri-0.56.0.txt` |
| epubcheck 5.4.0 | `epubcheck comment-in-selector.epub -u` | ERROR CSS-008; INVALID | `comment-in-selector.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the comment as an error (CSS-008).

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" type="text/css" href="style.css"/>` in the head of `content.xhtml` and `OEBPS/style.css` (`text/css`) in the manifest. `style.css` holds `.a/*note "0"*/ { margin: 0; }`, in UTF-8. The paragraph in `content.xhtml` has `class="a"`.

## History

- 2026-12-08: First version.
