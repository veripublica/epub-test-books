# An `iframe` with `loading="LAZY"` (valid)

- Book: `iframe-loading-uppercase.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-loading-uppercase/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#828](https://github.com/veripublica/epub-test-books/issues/828)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has loading="LAZY", in capital letters. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. lazy is a keyword of loading, and keywords are matched without regard to ASCII case.

## Question

In `content.xhtml`, an `iframe` has `loading="LAZY"`, in capital letters. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-03):

> The loading attribute is a lazy loading attribute. Its purpose is to indicate the policy for loading iframe elements that are outside the viewport.

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Valid. `lazy` is a keyword of `loading`, and keywords are matched without regard to ASCII case.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i iframe-loading-uppercase.epub -u --advisory` | no findings; VALID | `iframe-loading-uppercase.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-loading-uppercase.epub -u` | ERROR RSC-005; INVALID | `iframe-loading-uppercase.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><iframe src="about.xhtml" title="About this book" width="200" height="200" loading="LAZY"></iframe></p>`.

## History

- 2026-12-03: First version.
