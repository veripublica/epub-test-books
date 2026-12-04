# A `nav` with `aria-label` (valid)

- Book: `nav-aria-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/nav-aria-label/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#909](https://github.com/veripublica/epub-test-books/issues/909)
- Other clauses: ARIA in HTML `el-nav`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a nav has aria-label="See also". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. ARIA in HTML allows the global aria-* attributes on nav, and those that apply to its role, navigation. aria-label may name an element with that role.

## Question

In `content.xhtml`, a `nav` has `aria-label="See also"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (3.2.9 Requirements related to ARIA and to platform accessibility APIs; checked 2026-12-03):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-nav`](https://www.w3.org/TR/html-aria/#el-nav) (4. Document conformance requirements for use of ARIA attributes in HTML):

> Global aria-* attributes and any aria-* attributes applicable to the allowed roles.

## Expected result

Valid. ARIA in HTML allows the global `aria-*` attributes on `nav`, and those that apply to its role, `navigation`. `aria-label` may name an element with that role.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i nav-aria-label.epub -u --advisory` | no findings; VALID | `nav-aria-label.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck nav-aria-label.epub -u` | no findings; VALID | `nav-aria-label.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<nav aria-label="See also"><p><a href="about.xhtml">About this book</a></p></nav>`.

## History

- 2026-12-03: First version.
