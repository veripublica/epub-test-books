# An `@import` of a missing file after a rule with an invalid selector

- Book: `import-after-invalid-rule-missing.epub`, built from the EPUB 3 template
- Built by: `scripts/css-cascade-5/at-import/import-after-invalid-rule-missing/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #995
- Issue: [#995](https://github.com/veripublica/epub-test-books/issues/995)
- Other clauses: CSS Syntax Level 3 `style-rules`; Selectors Level 4 `invalid`, `w3c-partial`; EPUB 3.3 `sec-container-iri`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds p:foo { margin: 0; }, then @import "missing.css";, and there is no missing.css. The book is import-after-rule-missing with p changed to p:foo. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. p:foo is an invalid selector, so the style rule is invalid and is not one of the "valid at-rules and style rules" an @import must precede. The @import is then the first valid rule, so it is kept, and its URL, missing.css, names no file in the container. This is the counterpart of import-after-rule-missing (valid), where the preceding p rule survives parsing and the @import is dropped.

## Question

`style.css` holds `p:foo { margin: 0; }`, then `@import "missing.css";`, and there is no `missing.css`. The book is `import-after-rule-missing` with `p` changed to `p:foo`. Does a validator reject it?

## Clause

CSS Cascading and Inheritance Level 5, [`at-import`](https://www.w3.org/TR/css-cascade-5/#at-import) (2. Importing Style Sheets: the @import rule; Candidate Recommendation Snapshot, 13 January 2022):

> Any @import rules must precede all other valid at-rules and style rules in a style sheet (ignoring @charset and empty @layer definitions) and must not have any other valid at-rules or style rules between it and previous @import rules, or else the @import rule is invalid.

CSS Syntax Level 3, [`style-rules`](https://www.w3.org/TR/css-syntax-3/#style-rules) (8.1. Style rules; Candidate Recommendation Draft, 1 October 2026):

> The prelude of the qualified rule is parsed as a `<selector-list>`. If this returns failure, the entire style rule is invalid.

Selectors Level 4, [`invalid`](https://www.w3.org/TR/selectors-4/#invalid) (3.9. Invalid Selectors and Error Handling; Working Draft, 22 January 2026):

> a parsing error in a selector, e.g. an unrecognized token or a token which is not allowed at the current parsing point (see overall § 16 Grammar and per-selector syntax definitions), causes that selector to be invalid.

Selectors Level 4, [`w3c-partial`](https://www.w3.org/TR/selectors-4/#w3c-partial) (Partial implementations):

> So that authors can exploit the forward-compatible parsing rules to assign fallback values, CSS renderers must treat as invalid (and ignore as appropriate) any at-rules, properties, property values, keywords, and other syntactic constructs for which they have no usable level of support.

EPUB 3.3, [`sec-container-iri`](https://www.w3.org/TR/epub-33/#sec-container-iri):

> In addition, all relative-URL-with-fragment strings [url] MUST, after parsing, be equal to the content URL of an existing file in the OCF abstract container.

## Expected result

Invalid. `p:foo` is an invalid selector, so the style rule is invalid and is not one of the "valid at-rules and style rules" an `@import` must precede. The `@import` is then the first valid rule, so it is kept, and its URL, `missing.css`, names no file in the container. This is the counterpart of `import-after-rule-missing` (valid), where the preceding `p` rule survives parsing and the `@import` is dropped.

CSS result: The rule `p:foo { margin: 0; }` is dropped (an invalid selector), the `@import` is kept, and `missing.css` is requested.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.60.0 | `epubveri -i import-after-invalid-rule-missing.epub -u --advisory` | ERROR RSC-007, USAGE ADV-019; INVALID | `import-after-invalid-rule-missing.epubveri-0.60.0.txt` |
| epubcheck 5.4.0 | `epubcheck import-after-invalid-rule-missing.epub -u` | ERROR RSC-007; INVALID | `import-after-invalid-rule-missing.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

USAGE ADV-019 says browsers ignore the rule with `p:foo`, which is the reading the expected result rests on.

Every epubveri finding here is in its default output, except USAGE ADV-019, which is an `--advisory` finding.

## Build

`import-after-rule-missing` with the selector `p` changed to `p:foo`: `style.css` holds `p:foo { margin: 0; }`, then `@import "missing.css";`. There is no `missing.css`.

## History

- 2026-12-19: First version.
