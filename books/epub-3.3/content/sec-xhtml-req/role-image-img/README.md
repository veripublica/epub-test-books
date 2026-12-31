# An `img` with the role `image` (valid)

- Book: `role-image-img.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/role-image-img/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1225](https://github.com/veripublica/epub-test-books/issues/1225)
- Other clauses: HTML Living Standard `wai-aria`, ARIA in HTML `el-img`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an img with a text alternative has role="image". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The table of ARIA in HTML allows image as another name of img. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Question

In `content.xhtml`, an `img` with a text alternative has `role="image"`. Does a validator accept the role?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`wai-aria`](https://html.spec.whatwg.org/multipage/dom.html#wai-aria) (checked 2027-01-01):

> Conformance checker requirements for checking use of ARIA role and aria-* attributes on HTML elements are defined in ARIA in HTML.

ARIA in HTML, [`el-img`](https://www.w3.org/TR/html-aria/#el-img):

> (img or image is also allowed, but NOT RECOMMENDED.)

## Expected result

Valid. The table of ARIA in HTML allows `image` as another name of `img`. ARIA in HTML does not recommend a role that the element already has, so a warning would fit.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i role-image-img.epub -u --advisory` | ERROR RSC-005; INVALID | `role-image-img.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck role-image-img.epub -u` | ERROR RSC-005; INVALID | `role-image-img.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

A generated JPEG is added, and `content.xhtml` holds `<p><img src="image.jpg" alt="A small gray square." role="image"/></p>`. The accessibility metadata names the image.

## History

- 2027-01-01: First version.
