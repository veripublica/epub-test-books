# An `iframe` whose `sandbox` has the same keyword twice, `allow-forms allow-forms`

- Book: `iframe-sandbox-duplicate.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-sandbox-duplicate/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: paskal, in #1020
- Issue: [#1020](https://github.com/veripublica/epub-test-books/issues/1020)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has sandbox="allow-forms allow-forms". It is iframe-sandbox-tokens with the first keyword changed. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. allow-forms is an allowed keyword, but the tokens of the set must be unique. iframe-sandbox-tokens (valid) has two different keywords; iframe-sandbox-unknown-keyword has one HTML does not define.

## Question

In `content.xhtml`, an `iframe` has `sandbox="allow-forms allow-forms"`. It is `iframe-sandbox-tokens` with the first keyword changed. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-19):

> Its value must be an unordered set of unique space-separated tokens that are ASCII case-insensitive.

## Expected result

Invalid. `allow-forms` is an allowed keyword, but the tokens of the set must be unique. `iframe-sandbox-tokens` (valid) has two different keywords; `iframe-sandbox-unknown-keyword` has one HTML does not define.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.59.0 | `epubveri -i iframe-sandbox-duplicate.epub -u --advisory` | ERROR RSC-005; INVALID | `iframe-sandbox-duplicate.epubveri-0.59.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-sandbox-duplicate.epub -u` | ERROR RSC-005; INVALID | `iframe-sandbox-duplicate.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`iframe-sandbox-tokens` with `sandbox="allow-scripts allow-forms"` changed to `sandbox="allow-forms allow-forms"`.

## History

- 2026-12-19: First version.
