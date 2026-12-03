# A `form` with `method="POST"` (valid)

- Book: `form-method-uppercase.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/form-method-uppercase/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#761](https://github.com/veripublica/epub-test-books/issues/761)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a form has method="POST", in capital letters. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. post is a keyword of method, and keywords are matched without regard to ASCII case.

## Question

In `content.xhtml`, a `form` has `method="POST"`, in capital letters. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`form-submission-attributes`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#form-submission-attributes) (4.10.19.6 Form submission attributes; checked 2026-12-03):

> The method and formmethod content attributes are enumerated attributes with the following keywords and states:

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Valid. `post` is a keyword of `method`, and keywords are matched without regard to ASCII case.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i form-method-uppercase.epub -u --advisory` | no findings; VALID | `form-method-uppercase.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck form-method-uppercase.epub -u` | ERROR RSC-005; INVALID | `form-method-uppercase.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<form action="about.xhtml" method="POST"> <p><button>Send</button></p> </form>`. The manifest item of `content.xhtml` has the `scripted` property, because the document has a `form`.

## History

- 2026-12-03: First version.
