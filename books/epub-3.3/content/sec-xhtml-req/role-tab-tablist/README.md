# A list item with the role `tab` in a `tablist` (valid)

- Book: `role-tab-tablist.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-tab-tablist/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1265](https://github.com/veripublica/epub-test-books/issues/1265)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-ul`, ARIA in HTML `el-li`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a ul has role="tablist", and its li has role="tab". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The ul is a tab list and no longer a list, so its items may have any role. This is the near miss of role-tab-li.

## Question

In `content.xhtml`, a `ul` has `role="tablist"`, and its `li` has `role="tab"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-ul`](https://www.w3.org/TR/html-aria/#el-ul):

> Roles: group, listbox, menu, menubar, none, presentation, radiogroup, tablist, toolbar or tree.

ARIA in HTML, [`el-li`](https://www.w3.org/TR/html-aria/#el-li):

> Otherwise, any role if the parent list element does not expose an implicit or explicit list role.

## Expected result

Valid. The `ul` is a tab list and no longer a list, so its items may have any role. This is the near miss of `role-tab-li`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-tab-tablist.epub -u --advisory` | no findings; VALID | `role-tab-tablist.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-tab-tablist.epub -u` | no findings; VALID | `role-tab-tablist.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<ul role="tablist"><li role="tab" tabindex="0" aria-selected="true">One</li></ul>`.

## History

- 2027-01-01: First version.
