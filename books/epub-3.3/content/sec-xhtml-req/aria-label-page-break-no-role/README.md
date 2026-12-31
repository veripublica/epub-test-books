# `aria-label` on a page break marker with no role

- Book: `aria-label-page-break-no-role.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-page-break-no-role/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1282](https://github.com/veripublica/epub-test-books/issues/1282)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-span`, ARIA in HTML `docconformance`, ARIA in HTML `docconformance-naming`, EPUB 3.3 `sec-epub-type-attribute`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a page break marker is a span with epub:type="pagebreak", aria-label and no role. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. epub:type gives the span no ARIA role, so it stays an element that authors must not name. aria-label-page-break is the near miss.

## Question

In `content.xhtml`, a page break marker is a `span` with `epub:type="pagebreak"`, `aria-label` and no `role`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-span`](https://www.w3.org/TR/html-aria/#el-span):

> Naming Prohibited

ARIA in HTML, [`docconformance`](https://www.w3.org/TR/html-aria/#docconformance):

> Elements which are identified as Naming prohibited are those which authors MUST NOT specify an aria-label or aria-labelledby attribute, unless the element allows for its implicit role to be overwritten by an explicit WAI-ARIA role which allows naming from authors.

ARIA in HTML, [`docconformance-naming`](https://www.w3.org/TR/html-aria/#docconformance-naming):

> Authors MUST NOT specify aria-label or aria-labelledby on elements with implicit WAI-ARIA roles which cannot be named.

EPUB 3.3, [`sec-epub-type-attribute`](https://www.w3.org/TR/epub-33/#sec-epub-type-attribute):

> The values of the epub:type attribute do not enhance access through assistive technologies like screen readers as they do not map to the accessibility APIs used by these technologies.

## Expected result

Invalid. `epub:type` gives the `span` no ARIA role, so it stays an element that authors must not name. `aria-label-page-break` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-page-break-no-role.epub -u --advisory` | no findings; VALID | `aria-label-page-break-no-role.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-page-break-no-role.epub -u` | no findings; VALID | `aria-label-page-break-no-role.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` gets a paragraph that starts with `<span epub:type="pagebreak" id="page1" aria-label="1"/>`, and `nav.xhtml` a page list that links it. The accessibility metadata names the page break marker and the page list.

## History

- 2027-01-01: First version.
