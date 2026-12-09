# A table of contents with `aria-labelledby` (valid)

- Book: `toc-aria-labelledby.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/nav/sec-nav-toc/toc-aria-labelledby/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, after the library census that bindery-cli posted in [veripublica/epubveri#153](https://github.com/veripublica/epubveri/issues/153)
- Issue: [#911](https://github.com/veripublica/epub-test-books/issues/911)
- Other clauses: ARIA in HTML `el-nav`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In nav.xhtml, the nav with the table of contents has aria-labelledby="toc-title". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The navigation document is an XHTML content document, so HTML's rules apply to it. ARIA in HTML allows the global aria-* attributes on nav, and those that apply to its allowed roles. aria-labelledby names the table of contents for assistive technology.

## Question

In `nav.xhtml`, the `nav` with the table of contents has `aria-labelledby="toc-title"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (3.2.9 Requirements related to ARIA and to platform accessibility APIs; checked 2026-12-03):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-nav`](https://www.w3.org/TR/html-aria/#el-nav) (4. Document conformance requirements for use of ARIA attributes in HTML):

> Global aria-* attributes and any aria-* attributes applicable to the allowed roles.

## Expected result

Valid. The navigation document is an XHTML content document, so HTML's rules apply to it. ARIA in HTML allows the global `aria-*` attributes on `nav`, and those that apply to its allowed roles. `aria-labelledby` names the table of contents for assistive technology.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i toc-aria-labelledby.epub -u --advisory` | no findings; VALID | `toc-aria-labelledby.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck toc-aria-labelledby.epub -u` | ERROR RSC-005; INVALID | `toc-aria-labelledby.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** [w3c/epubcheck#1726](https://github.com/w3c/epubcheck/issues/1726).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

In `OEBPS/nav.xhtml`, the `nav` gets `aria-labelledby="toc-title"`, and its `h1` gets `id="toc-title"`.

## History

- 2026-12-03: First version.
