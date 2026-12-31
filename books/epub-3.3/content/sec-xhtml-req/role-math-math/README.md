# A `math` element with the role `math` (valid)

- Book: `role-math-math.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-math-math/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1234](https://github.com/veripublica/epub-test-books/issues/1234)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-math`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a math element has role="math". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. It is the role that the element already has, and the table allows it. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Question

In `content.xhtml`, a `math` element has `role="math"`. Does a validator accept the role?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-math`](https://www.w3.org/TR/html-aria/#el-math):

> No role other than math, which is NOT RECOMMENDED.

## Expected result

Valid. It is the role that the element already has, and the table allows it. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-math-math.epub -u --advisory` | ERROR RSC-005; INVALID | `role-math-math.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-math-math.epub -u` | ERROR RSC-005; INVALID | `role-math-math.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="x" role="math"><mi>x</mi></math></p>`, and the manifest item gets the `mathml` property.

## History

- 2027-01-01: First version.
