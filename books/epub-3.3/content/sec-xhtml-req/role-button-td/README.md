# A table cell with the role `button`

- Book: `role-button-td.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-button-td/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1259](https://github.com/veripublica/epub-test-books/issues/1259)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-td`, ARIA in HTML `conformance-checking-requirements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a td of a table with no role has role="button". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The table has the role table of its own, so a cell may have no role but cell.

## Question

In `content.xhtml`, a `td` of a table with no role has `role="button"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-td`](https://www.w3.org/TR/html-aria/#el-td):

> If the ancestor table element has role=table, grid, or treegrid, no role other than the following:

> If the ancestor table element is exposed as a role=table, then cell is allowed, but NOT RECOMMENDED.

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

## Expected result

Invalid. The table has the role `table` of its own, so a cell may have no role but `cell`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-button-td.epub -u --advisory` | no findings; VALID | `role-button-td.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-button-td.epub -u` | no findings; VALID | `role-button-td.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<table><tr><th>Year</th></tr><tr><td role="button">2026</td></tr></table>`.

## History

- 2027-01-01: First version.
