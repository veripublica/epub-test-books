# An `iframe` whose `sandbox` has two keywords (valid)

- Book: `iframe-sandbox-tokens.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/iframe-sandbox-tokens/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#829](https://github.com/veripublica/epub-test-books/issues/829)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an iframe has sandbox="allow-scripts allow-forms". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Both keywords are on the list, and their order does not matter.

## Question

In `content.xhtml`, an `iframe` has `sandbox="allow-scripts allow-forms"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-iframe-element`](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#the-iframe-element) (4.8.5 The iframe element; checked 2026-12-03):

> Its value must be an unordered set of unique space-separated tokens that are ASCII case-insensitive.

## Expected result

Valid. Both keywords are on the list, and their order does not matter.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i iframe-sandbox-tokens.epub -u --advisory` | no findings; VALID | `iframe-sandbox-tokens.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck iframe-sandbox-tokens.epub -u` | ERROR RSC-005; INVALID | `iframe-sandbox-tokens.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><iframe src="about.xhtml" title="About this book" width="200" height="200" sandbox="allow-scripts allow-forms"></iframe></p>`.

## History

- 2026-12-03: First version.
