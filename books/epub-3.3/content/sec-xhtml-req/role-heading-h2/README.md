# An `h2` with the role `heading` (valid)

- Book: `role-heading-h2.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-heading-h2/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1224](https://github.com/veripublica/epub-test-books/issues/1224)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-h1-h6`, WAI-ARIA 1.2 `requiredState`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an h2 has role="heading" and no aria-level. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role needs a level, and the element gives it: an h2 is at level 2. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Question

In `content.xhtml`, an `h2` has `role="heading"` and no `aria-level`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-h1-h6`](https://www.w3.org/TR/html-aria/#el-h1-h6):

> role=heading, aria-level = the number in the element's tag name

> (heading is also allowed, but NOT RECOMMENDED.)

WAI-ARIA 1.2, [`requiredState`](https://www.w3.org/TR/wai-aria-1.2/#requiredState):

> Content authors MUST provide a non-empty value for required states and properties.

> A host language attribute with the appropriate implicit WAI-ARIA semantic fulfills this requirement.

## Expected result

Valid. The role needs a level, and the element gives it: an `h2` is at level 2. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-heading-h2.epub -u --advisory` | ERROR RSC-005; INVALID | `role-heading-h2.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-heading-h2.epub -u` | ERROR RSC-005; INVALID | `role-heading-h2.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<h2 role="heading">Part</h2>` and a paragraph.

## History

- 2027-01-01: First version.
