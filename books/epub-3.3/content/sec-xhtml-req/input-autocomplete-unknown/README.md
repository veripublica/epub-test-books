# An `input` with an `autocomplete` value HTML does not define

- Book: `input-autocomplete-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-autocomplete-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#783](https://github.com/veripublica/epub-test-books/issues/783)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input has autocomplete="foo". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. foo is neither on nor off, and no autofill field has that name.

## Question

In `content.xhtml`, an `input` has `autocomplete="foo"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`autofilling-form-controls:-the-autocomplete-attribute`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#autofilling-form-controls:-the-autocomplete-attribute) (4.10.19.7.1 Autofilling form controls: the autocomplete attribute; checked 2026-12-03):

> When wearing the autofill expectation mantle, the autocomplete attribute, if specified, must have a value that is an ordered set of space-separated tokens consisting of either a single token that is an ASCII case-insensitive match for the string "off", or a single token that is an ASCII case-insensitive match for the string "on", or autofill detail tokens.

## Expected result

Invalid. `foo` is neither `on` nor `off`, and no autofill field has that name.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-autocomplete-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `input-autocomplete-unknown.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-autocomplete-unknown.epub -u` | no findings; VALID | `input-autocomplete-unknown.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" autocomplete="foo" aria-label="Word"/></p>`.

## History

- 2026-12-03: First version.
