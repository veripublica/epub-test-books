# A list item with the deprecated role `doc-endnote` (valid)

- Book: `role-doc-endnote-li.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-doc-endnote-li/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1266](https://github.com/veripublica/epub-test-books/issues/1266)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `el-li`, ARIA in HTML `docconformance-deprecated`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a li in a ul has role="doc-endnote". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The row of li names this role as deprecated and says SHOULD NOT, so it asks for a warning and not for an error.

## Question

In `content.xhtml`, a `li` in a `ul` has `role="doc-endnote"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-li`](https://www.w3.org/TR/html-aria/#el-li):

> Authors SHOULD NOT use the following deprecated DPub Roles: doc-biblioentry, doc-endnote.

ARIA in HTML, [`docconformance-deprecated`](https://www.w3.org/TR/html-aria/#docconformance-deprecated):

> The following roles and attributes are deprecated features of ARIA and DPub ARIA. Conformance checkers MUST warn authors about the deprecated status of these features.

## Expected result

Valid. The row of `li` names this role as deprecated and says SHOULD NOT, so it asks for a warning and not for an error.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-doc-endnote-li.epub -u --advisory` | WARNING RSC-017; VALID | `role-doc-endnote-li.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-doc-endnote-li.epub -u` | WARNING RSC-017; VALID | `role-doc-endnote-li.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

WARNING RSC-017 says that the role is deprecated, as ARIA in HTML asks. It does not change the verdict.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ul><li role="doc-endnote">A note.</li></ul>`.

## History

- 2027-01-01: First version.
