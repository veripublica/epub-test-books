# A `form` with `method="put"`

- Book: `form-method-put.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/form-method-put/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#762](https://github.com/veripublica/epub-test-books/issues/762)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a form has method="put". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The keywords of method are get, post and dialog. put is none of them.

## Question

In `content.xhtml`, a `form` has `method="put"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`form-submission-attributes`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#form-submission-attributes) (4.10.19.6 Form submission attributes; checked 2026-12-03):

> The method and formmethod content attributes are enumerated attributes with the following keywords and states:

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Invalid. The keywords of `method` are `get`, `post` and `dialog`. `put` is none of them.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i form-method-put.epub -u --advisory` | ERROR RSC-005; INVALID | `form-method-put.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck form-method-put.epub -u` | ERROR RSC-005; INVALID | `form-method-put.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<form action="about.xhtml" method="put"> <p><button>Send</button></p> </form>`. The manifest item of `content.xhtml` has the `scripted` property, because the document has a `form`.

## History

- 2026-12-03: First version.
