# A `div` with the role `switch` and no `aria-checked`

- Book: `role-switch-no-state.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-switch-no-state/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1221](https://github.com/veripublica/epub-test-books/issues/1221)
- Other clauses: HTML Living Standard `wai-aria`, WAI-ARIA 1.2 `requiredState`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a div has role="switch" and no aria-checked. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The role switch requires aria-checked, and a div has no attribute of its own that gives the state. This is the near miss of role-switch-checkbox.

## Question

In `content.xhtml`, a `div` has `role="switch"` and no `aria-checked`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

WAI-ARIA 1.2, [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch):

> aria-checked

WAI-ARIA 1.2, [`requiredState`](https://www.w3.org/TR/wai-aria-1.2/#requiredState):

> Content authors MUST provide a non-empty value for required states and properties.

## Expected result

Invalid. The role `switch` requires `aria-checked`, and a `div` has no attribute of its own that gives the state. This is the near miss of `role-switch-checkbox`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-switch-no-state.epub -u --advisory` | ERROR RSC-005; INVALID | `role-switch-no-state.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-switch-no-state.epub -u` | ERROR RSC-005; INVALID | `role-switch-no-state.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div role="switch" tabindex="0">Night mode</div>`.

## History

- 2027-01-01: First version.
