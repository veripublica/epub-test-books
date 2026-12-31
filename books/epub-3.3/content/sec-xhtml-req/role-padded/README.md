# A `role` with spaces around the value (valid)

- Book: `role-padded.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-padded/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1236](https://github.com/veripublica/epub-test-books/issues/1236)
- Other clauses: HTML Living Standard `wai-aria`, WAI-ARIA 1.2 `host_general_role`, HTML Living Standard `space-separated-tokens`, ARIA in HTML `el-p`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p has role=" note ", with a space on each side. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The value of role is a list of tokens, and such a list may begin and end with white space.

## Question

In `content.xhtml`, a `p` has `role=" note "`, with a space on each side. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

WAI-ARIA 1.2, [`host_general_role`](https://www.w3.org/TR/wai-aria-1.2/#host_general_role):

> The attribute value MUST allow a token list as the value;

HTML Living Standard, [`space-separated-tokens`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#space-separated-tokens) (checked 2027-01-01):

> A string containing a set of space-separated tokens may have leading or trailing ASCII whitespace.

ARIA in HTML, [`el-p`](https://www.w3.org/TR/html-aria/#el-p):

> Any role, though paragraph is NOT RECOMMENDED.

## Expected result

Valid. The value of `role` is a list of tokens, and such a list may begin and end with white space.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-padded.epub -u --advisory` | ERROR RSC-005; INVALID | `role-padded.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-padded.epub -u` | ERROR RSC-005; INVALID | `role-padded.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p role=" note ">Content.</p>`.

## History

- 2027-01-01: First version.
