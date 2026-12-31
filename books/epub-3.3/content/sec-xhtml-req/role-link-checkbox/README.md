# A checkbox with the role `link`

- Book: `role-link-checkbox.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-link-checkbox/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1250](https://github.com/veripublica/epub-test-books/issues/1250)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-input-checkbox`, ARIA in HTML `conformance-checking-requirements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type checkbox has role="link". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. link is not among the roles for a checkbox. role-switch-checkbox shows one that is.

## Question

In `content.xhtml`, an `input` of type `checkbox` has `role="link"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-input-checkbox`](https://www.w3.org/TR/html-aria/#el-input-checkbox):

> Roles: menuitemcheckbox, option or switch; button if used with aria-pressed. (checkbox is also allowed, but NOT RECOMMENDED.)

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

## Expected result

Invalid. `link` is not among the roles for a checkbox. `role-switch-checkbox` shows one that is.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-link-checkbox.epub -u --advisory` | no findings; VALID | `role-link-checkbox.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-link-checkbox.epub -u` | ERROR RSC-005; INVALID | `role-link-checkbox.epubcheck-5.4.0.txt` |

epubcheck agrees with the expected result. epubveri does not: it reports no error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.

## Build

`content.xhtml` holds `<p><label><input type="checkbox" role="link"/> Night mode</label></p>`.

## History

- 2027-01-01: First version.
