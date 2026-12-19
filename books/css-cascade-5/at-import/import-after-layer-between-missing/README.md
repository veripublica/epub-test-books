# An `@import` of a missing file after an `@import` and an empty `@layer`

- Book: `import-after-layer-between-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/css-cascade-5/at-import/import-after-layer-between-missing/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: paskal, in #1026
- Issue: [#1026](https://github.com/veripublica/epub-test-books/issues/1026)
- Other clauses: CSS Cascading and Inheritance Level 5 `layer-empty`; CSS Syntax Level 3 `css-stylesheets`; EPUB 3.3 `sec-container-iri`, `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds @import "b.css";, then @layer a;, then @import "missing.css";, then p { margin: 0; }. b.css, in the manifest, holds p { margin: 0; }; there is no missing.css. The book is import-after-layer-statement with the @layer moved after the first @import and a second @import of a missing file after it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The second @import has a valid at-rule, @layer a;, between it and the previous @import, so it is invalid and dropped, as the note in 6.4.4.2 says, and missing.css is never requested. This is the reading import-after-rule-missing uses: a dropped rule refers to no file. import-after-layer-statement covers an empty @layer before the first @import only.

## Question

`style.css` holds `@import "b.css";`, then `@layer a;`, then `@import "missing.css";`, then `p { margin: 0; }`. `b.css`, in the manifest, holds `p { margin: 0; }`; there is no `missing.css`. The book is `import-after-layer-statement` with the `@layer` moved after the first `@import` and a second `@import` of a missing file after it. Does a validator accept it?

## Clause

CSS Cascading and Inheritance Level 5, [`at-import`](https://www.w3.org/TR/css-cascade-5/#at-import) (2. Importing Style Sheets: the @import rule; Candidate Recommendation Snapshot, 13 January 2022):

> Any @import rules must precede all other valid at-rules and style rules in a style sheet (ignoring @charset and empty @layer definitions) and must not have any other valid at-rules or style rules between it and previous @import rules, or else the @import rule is invalid.

The same specification, [`layer-empty`](https://www.w3.org/TR/css-cascade-5/#layer-empty) (6.4.4.2. Declaring Without Styles: the @layer statement at-rule), in a note:

> Note: No @layer rules are allowed between @import and @namespace rules. Any @layer rule that comes after an @import or @namespace rule will cause any subsequent @import or @namespace rules to be ignored.

CSS Syntax Level 3, [`css-stylesheets`](https://www.w3.org/TR/css-syntax-3/#css-stylesheets) (8. CSS stylesheets; Candidate Recommendation Draft, 1 October 2026):

> If any style rule is invalid, or any at-rule is not recognized or is invalid according to its grammar or context, it’s a parse error. Discard that rule.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> A CSS style sheet: […] MAY include any CSS properties, with the following exceptions:

> It MUST NOT include the direction property [css-writing-modes-3].

> It MUST NOT include the unicode-bidi property [css-writing-modes-3].

> MUST be encoded in UTF-8 or UTF-16 [unicode], with UTF-8 as the RECOMMENDED encoding.

## Expected result

Valid. The second `@import` has a valid at-rule, `@layer a;`, between it and the previous `@import`, so it is invalid and dropped, as the note in 6.4.4.2 says, and `missing.css` is never requested. This is the reading `import-after-rule-missing` uses: a dropped rule refers to no file. `import-after-layer-statement` covers an empty `@layer` before the first `@import` only.

CSS result: The first `@import` and `@layer a;` are kept, the second `@import` is dropped (a parse error), and `missing.css` is not requested. The kept rules are `@import "b.css";`, `@layer a;` and `p { margin: 0; }`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i import-after-layer-between-missing.epub -u --advisory` | ERROR RSC-007; INVALID | `import-after-layer-between-missing.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck import-after-layer-between-missing.epub -u` | ERROR RSC-007; INVALID | `import-after-layer-between-missing.epubcheck-5.4.0.txt` |

Neither agrees with the expected result. Both report the dropped `@import` as a reference to a missing file (RSC-007).

- **epubveri: wrong error.** No upstream issue. epubveri drops an `@import` that follows a style rule (`import-after-rule-missing`), but not one that follows an `@layer` statement after an earlier `@import`.
- **epubcheck: wrong error.** The same as in `import-after-rule-missing`, [w3c/epubcheck#1787](https://github.com/w3c/epubcheck/issues/1787).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`style.css` holds `@import "b.css";`, then `@layer a;`, then `@import "missing.css";`, then `p { margin: 0; }`. `b.css`, in the manifest, holds `p { margin: 0; }`; there is no `missing.css`. It is `import-after-layer-statement` with the `@layer` moved after the first `@import` and a second `@import` after it.

## History

- 2026-12-19: First version.
