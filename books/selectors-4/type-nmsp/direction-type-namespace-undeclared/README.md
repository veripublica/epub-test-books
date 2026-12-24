# `direction: rtl` in a rule whose type selector has an undeclared namespace prefix, `epub|p`

- Book: `direction-type-namespace-undeclared.epub`, built from the EPUB 3 template
- Built by: `scripts/selectors-4/type-nmsp/direction-type-namespace-undeclared/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: paskal, in #1023
- Issue: [#1023](https://github.com/veripublica/epub-test-books/issues/1023)
- Other clauses: CSS Syntax Level 3 `style-rules`, `css-stylesheets`; EPUB 3.3 `sec-css-req`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

style.css holds epub|p { direction: rtl; } and no @namespace rule. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The epub prefix is not declared, so the type selector is invalid and CSS drops the rule. The parsed style sheet holds no direction property, which is what EPUB 3.3 forbids (w3c/epub-specs#3115, as in direction-attribute-namespace-undeclared). That set shows the rule for an attribute selector, [epub|type~="footnote"]; Selectors 4 states it separately for type selectors, and no set has a prefixed type selector.

## Question

`style.css` holds `epub|p { direction: rtl; }` and no `@namespace` rule. Does a validator accept the book?

## Clause

Selectors Level 4, [`type-nmsp`](https://www.w3.org/TR/selectors-4/#type-nmsp) (5.3. Namespaces in Elemental Selectors; Working Draft, 22 January 2026):

> A type selector or universal selector containing a namespace prefix that has not been previously declared is an invalid selector.

CSS Syntax Level 3, [`style-rules`](https://www.w3.org/TR/css-syntax-3/#style-rules) (8.1. Style rules; Candidate Recommendation Draft, 1 October 2026):

> The prelude of the qualified rule is parsed as a `<selector-list>`. If this returns failure, the entire style rule is invalid.

CSS Syntax Level 3, [`css-stylesheets`](https://www.w3.org/TR/css-syntax-3/#css-stylesheets) (8. CSS stylesheets; Candidate Recommendation Draft, 1 October 2026):

> If any style rule is invalid, or any at-rule is not recognized or is invalid according to its grammar or context, it’s a parse error. Discard that rule.

EPUB 3.3, [`sec-css-req`](https://www.w3.org/TR/epub-33/#sec-css-req):

> It MUST NOT include the direction property [css-writing-modes-3].

## Expected result

Valid. The `epub` prefix is not declared, so the type selector is invalid and CSS drops the rule. The parsed style sheet holds no `direction` property, which is what EPUB 3.3 forbids (w3c/epub-specs#3115, as in `direction-attribute-namespace-undeclared`). That set shows the rule for an attribute selector, `[epub|type~="footnote"]`; Selectors 4 states it separately for type selectors, and no set has a prefixed type selector.

CSS result: The rule is dropped (an invalid selector); the sheet holds no rules.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.61.0 | `epubveri -i direction-type-namespace-undeclared.epub -u --advisory` | USAGE CSS-008; VALID | `direction-type-namespace-undeclared.epubveri-0.61.0.txt` |
| epubcheck 5.4.0 | `epubcheck direction-type-namespace-undeclared.epub -u` | ERROR CSS-001; INVALID | `direction-type-namespace-undeclared.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports the dropped `direction` declaration as an error (CSS-001).

USAGE CSS-008, from epubveri, says the prefix is undeclared, which is why the rule is dropped.

- **epubcheck: wrong error.** The same as in `direction-attribute-namespace-undeclared`, [w3c/epubcheck#1781](https://github.com/w3c/epubcheck/issues/1781).

Every epubveri finding here is in its default output, except the USAGE messages, which need `-u`. None is an `--advisory` finding.

## Build

`OEBPS/style.css` holds `epub|p { direction: rtl; }` and no `@namespace` rule, and `content.xhtml` links to it.

## History

- 2026-12-19: First version.
