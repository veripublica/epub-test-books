# Two roles on one element (valid)

- Book: `role-two-tokens.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-two-tokens/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1235](https://github.com/veripublica/epub-test-books/issues/1235)
- Other clauses: HTML Living Standard `wai-aria`, WAI-ARIA 1.2 `host_general_role`, ARIA in HTML `el-p`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p has role="none presentation". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The value of role is a list, and each of its two roles is allowed on a p. The first one that a reading system knows is used.

## Question

In `content.xhtml`, a `p` has `role="none presentation"`. Does a validator accept a list of roles?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

WAI-ARIA 1.2, [`host_general_role`](https://www.w3.org/TR/wai-aria-1.2/#host_general_role):

> The attribute value MUST allow a token list as the value;

ARIA in HTML, [`el-p`](https://www.w3.org/TR/html-aria/#el-p):

> Any role, though paragraph is NOT RECOMMENDED.

## Expected result

Valid. The value of `role` is a list, and each of its two roles is allowed on a `p`. The first one that a reading system knows is used.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-two-tokens.epub -u --advisory` | ERROR RSC-005; INVALID | `role-two-tokens.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-two-tokens.epub -u` | ERROR RSC-005; INVALID | `role-two-tokens.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p role="none presentation">Content.</p>`.

## History

- 2027-01-01: First version.
