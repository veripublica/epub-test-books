# An `img` with the role `meter` (valid)

- Book: `role-meter-img.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-meter-img/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1226](https://github.com/veripublica/epub-test-books/issues/1226)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-img`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img with a text alternative has role="meter" and aria-valuenow. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. meter is in the list of roles for an img that has a name, and the aria-valuenow that the role requires is there.

## Question

In `content.xhtml`, an `img` with a text alternative has `role="meter"` and `aria-valuenow`. Does a validator accept the role?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-img`](https://www.w3.org/TR/html-aria/#el-img):

> Roles: button, checkbox, link, math, menuitem, menuitemcheckbox, menuitemradio, meter, option, progressbar, radio, scrollbar, separator, slider, switch, tab or treeitem.

WAI-ARIA 1.2, [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter):

> aria-valuenow

## Expected result

Valid. `meter` is in the list of roles for an `img` that has a name, and the `aria-valuenow` that the role requires is there.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-meter-img.epub -u --advisory` | ERROR RSC-005; INVALID | `role-meter-img.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-meter-img.epub -u` | ERROR RSC-005; INVALID | `role-meter-img.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added, and `content.xhtml` holds `<p><img src="image.jpg" alt="Battery" role="meter" aria-valuenow="60"/></p>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
