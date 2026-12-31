# A `b` with the role `generic` (valid)

- Book: `role-generic-b.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-generic-b/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1237](https://github.com/veripublica/epub-test-books/issues/1237)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-b`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a b has role="generic". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role is allowed and SHOULD NOT be used, so a warning would fit and an error would not.

## Question

In `content.xhtml`, a `b` has `role="generic"`. Does a validator accept the role?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-b`](https://www.w3.org/TR/html-aria/#el-b):

> Any role, though generic SHOULD NOT be used.

## Expected result

Valid. The role is allowed and SHOULD NOT be used, so a warning would fit and an error would not.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-generic-b.epub -u --advisory` | ERROR RSC-005; INVALID | `role-generic-b.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-generic-b.epub -u` | ERROR RSC-005; INVALID | `role-generic-b.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>Some <b role="generic">bold</b> text.</p>`.

## History

- 2027-01-01: First version.
