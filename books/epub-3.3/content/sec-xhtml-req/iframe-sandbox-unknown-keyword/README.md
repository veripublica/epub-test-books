# An `iframe` whose `sandbox` has a keyword HTML does not define, `allow-everything`

- Book: `iframe-sandbox-unknown-keyword.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-sandbox-unknown-keyword/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1006
- Issue: [#1006](https://github.com/veripublica/epub-test-books/issues/1006)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has sandbox="allow-everything". It is iframe-sandbox-tokens with the value changed. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. allow-everything is not one of the thirteen allowed values. iframe-sandbox-tokens (valid) has two allowed keywords; iframe-sandbox-duplicate repeats one.

## Question

In `content.xhtml`, an `iframe` has `sandbox="allow-everything"`. It is `iframe-sandbox-tokens` with the value changed. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-19):

> Its value must be an unordered set of unique space-separated tokens that are ASCII case-insensitive. The allowed values are:

## Expected result

Invalid. `allow-everything` is not one of the thirteen allowed values. `iframe-sandbox-tokens` (valid) has two allowed keywords; `iframe-sandbox-duplicate` repeats one.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i iframe-sandbox-unknown-keyword.epub -u --advisory` | ERROR RSC-005; INVALID | `iframe-sandbox-unknown-keyword.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-sandbox-unknown-keyword.epub -u` | ERROR RSC-005; INVALID | `iframe-sandbox-unknown-keyword.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`iframe-sandbox-tokens` with `sandbox="allow-scripts allow-forms"` changed to `sandbox="allow-everything"`.

## History

- 2026-12-19: First version.
