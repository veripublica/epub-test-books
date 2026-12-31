# A `ul` with the deprecated role `directory` (valid)

- Book: `role-directory-ul.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-directory-ul/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1238](https://github.com/veripublica/epub-test-books/issues/1238)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-ul`, ARIA in HTML `docconformance-deprecated`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a ul has role="directory". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The role is deprecated and SHOULD NOT be used. ARIA in HTML asks a checker for a warning, not for an error.

## Question

In `content.xhtml`, a `ul` has `role="directory"`. Does a validator accept the role?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-ul`](https://www.w3.org/TR/html-aria/#el-ul):

> Authors SHOULD NOT use the deprecated directory role.

ARIA in HTML, [`docconformance-deprecated`](https://www.w3.org/TR/html-aria/#docconformance-deprecated):

> The following roles and attributes are deprecated features of ARIA and DPub ARIA. Conformance checkers MUST warn authors about the deprecated status of these features.

## Expected result

Valid. The role is deprecated and SHOULD NOT be used. ARIA in HTML asks a checker for a warning, not for an error.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-directory-ul.epub -u --advisory` | ERROR RSC-005; INVALID | `role-directory-ul.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-directory-ul.epub -u` | ERROR RSC-005; INVALID | `role-directory-ul.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ul role="directory"><li>One</li><li>Two</li></ul>`.

## History

- 2027-01-01: First version.
