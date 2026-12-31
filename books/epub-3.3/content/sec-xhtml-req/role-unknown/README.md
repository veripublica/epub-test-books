# A `role` that does not exist

- Book: `role-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1239](https://github.com/veripublica/epub-test-books/issues/1239)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-ul`, ARIA in HTML `conformance-checking-requirements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a ul has role="nosuchrole". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The table lists the roles that a ul may have, and this is not one of them. This is the near miss of the sets with an allowed role.

## Question

In `content.xhtml`, a `ul` has `role="nosuchrole"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-ul`](https://www.w3.org/TR/html-aria/#el-ul):

> Roles: group, listbox, menu, menubar, none, presentation, radiogroup, tablist, toolbar or tree. (list is also allowed, but NOT RECOMMENDED.)

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

## Expected result

Invalid. The table lists the roles that a `ul` may have, and this is not one of them. This is the near miss of the sets with an allowed role.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `role-unknown.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-unknown.epub -u` | ERROR RSC-005; INVALID | `role-unknown.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ul role="nosuchrole"><li>One</li><li>Two</li></ul>`.

## History

- 2027-01-01: First version.
