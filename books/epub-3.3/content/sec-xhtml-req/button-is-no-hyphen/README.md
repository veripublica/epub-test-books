# A `button` whose `is` value has no hyphen

- Book: `button-is-no-hyphen.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/button-is-no-hyphen/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#863](https://github.com/veripublica/epub-test-books/issues/863)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button has is="x". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A valid custom element name contains a hyphen, and x has none.

## Question

In `content.xhtml`, a `button` has `is="x"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`custom-elements-core-concepts`](https://html.spec.whatwg.org/multipage/custom-elements.html#custom-elements-core-concepts) (4.13.3 Core concepts; checked 2026-12-03):

> their defined name is used as the value of the is attribute, which therefore must be a valid custom element name

> name contains a U+002D (-); and

## Expected result

Invalid. A valid custom element name contains a hyphen, and `x` has none.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i button-is-no-hyphen.epub -u --advisory` | ERROR RSC-005; INVALID | `button-is-no-hyphen.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck button-is-no-hyphen.epub -u` | no findings; VALID | `button-is-no-hyphen.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button" is="x">Start</button></p>`.

## History

- 2026-12-03: First version.
