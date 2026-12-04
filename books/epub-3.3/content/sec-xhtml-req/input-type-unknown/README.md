# An `input` with a type HTML does not define

- Book: `input-type-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-type-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#772](https://github.com/veripublica/epub-test-books/issues/772)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input has type="foo". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. foo is not a keyword of type. Browsers treat the control as a text field, but that is a rule for browsers, not for authors.

## Question

In `content.xhtml`, an `input` has `type="foo"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-input-element`](https://html.spec.whatwg.org/multipage/input.html#the-input-element) (4.10.5 The input element; checked 2026-12-03):

> It is an enumerated attribute with the following keywords and states:

HTML Living Standard, [`keywords-and-enumerated-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) (2.3.3 Keywords and enumerated attributes; checked 2026-12-03):

> For authoring conformance purposes, if an enumerated attribute is specified, the attribute's value must be one of: An ASCII case-insensitive match for one of the conforming keywords for that attribute, with no leading or trailing whitespace.

## Expected result

Invalid. `foo` is not a keyword of `type`. Browsers treat the control as a text field, but that is a rule for browsers, not for authors.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-type-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `input-type-unknown.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-type-unknown.epub -u` | ERROR RSC-005; INVALID | `input-type-unknown.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="foo" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
