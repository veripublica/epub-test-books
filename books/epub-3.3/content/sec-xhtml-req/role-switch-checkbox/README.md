# A checkbox with the role `switch` (valid)

- Book: `role-switch-checkbox.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-switch-checkbox/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1220](https://github.com/veripublica/epub-test-books/issues/1220)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-input-checkbox`, WAI-ARIA 1.2 `requiredState`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type checkbox has role="switch" and no aria-checked. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role needs a checked state, and the checkbox gives it. ARIA in HTML even forbids aria-checked here. role-switch-no-state is the near miss.

## Question

In `content.xhtml`, an `input` of type `checkbox` has `role="switch"` and no `aria-checked`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-input-checkbox`](https://www.w3.org/TR/html-aria/#el-input-checkbox):

> Authors MUST NOT use the aria-checked attribute on input type=checkbox elements.

> The HTML checked attribute can be used instead of the aria-checked attribute for menuitemcheckbox, option or switch roles when used on type=checkbox.

WAI-ARIA 1.2, [`requiredState`](https://www.w3.org/TR/wai-aria-1.2/#requiredState):

> Content authors MUST provide a non-empty value for required states and properties.

> A host language attribute with the appropriate implicit WAI-ARIA semantic fulfills this requirement.

## Expected result

Valid. The role needs a checked state, and the checkbox gives it. ARIA in HTML even forbids `aria-checked` here. `role-switch-no-state` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-switch-checkbox.epub -u --advisory` | ERROR RSC-005; INVALID | `role-switch-checkbox.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-switch-checkbox.epub -u` | no findings; VALID | `role-switch-checkbox.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><label><input type="checkbox" role="switch"/> Night mode</label></p>`.

## History

- 2027-01-01: First version.
