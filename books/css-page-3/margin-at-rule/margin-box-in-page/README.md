# A page-margin box inside `@page`, `@bottom-center` (valid)

- Book: `margin-box-in-page.epub`, built from the EPUB 3 template
- Built by: `scripts/css-page-3/margin-at-rule/margin-box-in-page/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, in the follow-up to the library census in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#924](https://github.com/veripublica/epub-test-books/issues/924)
- Other clauses: EPUB 3.3 `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds @page { margin: 1em; @bottom-center { content: counter(page); } }. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. @bottom-center is a margin at-rule, and it stands inside @page, where CSS Paged Media 3 puts margin at-rules. The margin declaration comes before it, as the specification advises. Nothing in the sheet is a property that EPUB 3.3 forbids.

## Question

`style.css` holds `@page { margin: 1em; @bottom-center { content: counter(page); } }`. Does a validator accept the book?

## Clause

CSS Paged Media Module Level 3, [`margin-at-rules`](https://www.w3.org/TR/css-page-3/#margin-at-rules) (5.1 At-rules for page-margin boxes; Working Draft, 14 September 2023):

> Page-margin boxes are created by margin at-rules inside the page context.

> A margin at-rule is an at-rule that identifies the page-margin box (e.g. @top-left) and a block of descriptors (said to be in the margin context).

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> A CSS style sheet: […] MAY include any CSS properties, with the following exceptions:

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

> MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Valid. `@bottom-center` is a margin at-rule, and it stands inside `@page`, where CSS Paged Media 3 puts margin at-rules. The `margin` declaration comes before it, as the specification advises. Nothing in the sheet is a property that EPUB 3.3 forbids.

CSS result: One `@page` rule, kept, with one declaration, `margin: 1em`, and one `@bottom-center` margin rule holding `content: counter(page)`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i margin-box-in-page.epub -u --advisory` | no findings; VALID | `margin-box-in-page.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck margin-box-in-page.epub -u` | ERROR CSS-008, ERROR CSS-008, ERROR CSS-008; INVALID | `margin-box-in-page.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the margin at-rule as errors (CSS-008).

- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

The EPUB 3 template, with `<link rel="stylesheet" type="text/css" href="style.css"/>` in the head of `content.xhtml` and `OEBPS/style.css` (`text/css`) in the manifest. `style.css` holds `@page { margin: 1em; @bottom-center { content: counter(page); } }`, in UTF-8.

## History

- 2026-12-08: First version.
