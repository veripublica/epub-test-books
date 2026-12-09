# A `meter` without `value`

- Book: `meter-no-value.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/meter-no-value/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#776](https://github.com/veripublica/epub-test-books/issues/776)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a meter has no value attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. value is required.

## Question

In `content.xhtml`, a `meter` has no `value` attribute. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-meter-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-meter-element) (4.10.14 The meter element; checked 2026-12-03):

> Authoring requirements: The value attribute must be specified.

## Expected result

Invalid. `value` is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i meter-no-value.epub -u --advisory` | ERROR RSC-005; INVALID | `meter-no-value.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck meter-no-value.epub -u` | ERROR RSC-005; INVALID | `meter-no-value.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><meter>Half</meter></p>`.

## History

- 2026-12-03: First version.
