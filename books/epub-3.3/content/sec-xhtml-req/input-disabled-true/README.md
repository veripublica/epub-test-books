# An `input` with `disabled="true"`

- Book: `input-disabled-true.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-disabled-true/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#771](https://github.com/veripublica/epub-test-books/issues/771)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input has disabled="true". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. disabled is a boolean attribute, so its value is empty or disabled.

## Question

In `content.xhtml`, an `input` has `disabled="true"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`boolean-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes) (2.3.2 Boolean attributes; checked 2026-12-03):

> If the attribute is present, its value must either be the empty string or a value that is an ASCII case-insensitive match for the attribute's canonical name, with no leading or trailing whitespace.

HTML Living Standard, [`boolean-attributes`](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes) (2.3.2 Boolean attributes; checked 2026-12-03):

> The values "true" and "false" are not allowed on boolean attributes.

## Expected result

Invalid. `disabled` is a boolean attribute, so its value is empty or `disabled`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i input-disabled-true.epub -u --advisory` | ERROR RSC-005; INVALID | `input-disabled-true.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-disabled-true.epub -u` | ERROR RSC-005; INVALID | `input-disabled-true.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" disabled="true" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
