# An `img` with empty `alt` and the role `button`

- Book: `role-button-img-empty-alt.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-button-img-empty-alt/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1263](https://github.com/veripublica/epub-test-books/issues/1263)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-img-no-name`, ARIA in HTML `conformance-checking-requirements`, ARIA in HTML `docconformance`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img with alt="" and no other name has role="button". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. alt="" says that the image is decoration, and then it may have no role but none or presentation.

## Question

In `content.xhtml`, an `img` with `alt=""` and no other name has `role="button"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-img-no-name`](https://www.w3.org/TR/html-aria/#el-img-no-name):

> No role other than the role=none or presentation roles, which are NOT RECOMMENDED.

ARIA in HTML, [`conformance-checking-requirements`](https://www.w3.org/TR/html-aria/#conformance-checking-requirements):

> A conforming document MUST NOT contain any elements with author defined role or aria-* attributes with values other than those which, per this specification, authors MAY use on each HTML element in 4. Document conformance requirements for use of ARIA attributes in HTML.

ARIA in HTML, [`docconformance`](https://www.w3.org/TR/html-aria/#docconformance):

> If a cell in the third column includes the term No role it indicates that authors MUST NOT overwrite the implicit ARIA semantics, or native semantics of the HTML element.

## Expected result

Invalid. `alt=""` says that the image is decoration, and then it may have no role but `none` or `presentation`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-button-img-empty-alt.epub -u --advisory` | no findings; VALID | `role-button-img-empty-alt.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-button-img-empty-alt.epub -u` | no findings; VALID | `role-button-img-empty-alt.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

A generated JPEG is added, and `content.xhtml` holds `<p><img src="image.jpg" alt="" role="button"/></p>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
