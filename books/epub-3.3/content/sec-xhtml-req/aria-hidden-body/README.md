# `aria-hidden="true"` on `body`

- Book: `aria-hidden-body.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-hidden-body/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1273](https://github.com/veripublica/epub-test-books/issues/1273)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-body`, ARIA in HTML `conformance-checking-requirements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

The body of content.xhtml has aria-hidden="true". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The row of body forbids it. It would hide the whole document from assistive technology.

## Question

The `body` of `content.xhtml` has `aria-hidden="true"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-body`](https://www.w3.org/TR/html-aria/#el-body):

> Otherwise, global aria-* attributes allowed for the generic role, with the exception that authors MUST NOT specify aria-hidden=true on the body element.

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

## Expected result

Invalid. The row of `body` forbids it. It would hide the whole document from assistive technology.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-hidden-body.epub -u --advisory` | no findings; VALID | `aria-hidden-body.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-hidden-body.epub -u` | no findings; VALID | `aria-hidden-body.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`aria-hidden="true"` is added to the `body` of `content.xhtml`.

## History

- 2027-01-01: First version.
