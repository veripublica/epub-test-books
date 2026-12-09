# A `button` whose `is` value is a custom element name (valid)

- Book: `button-is-custom-name.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/button-is-custom-name/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#864](https://github.com/veripublica/epub-test-books/issues/864)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button has is="x-y". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. x-y begins with a small letter and contains a hyphen. This is the valid twin of button-is-no-hyphen.

## Question

In `content.xhtml`, a `button` has `is="x-y"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`custom-elements-core-concepts`](https://html.spec.whatwg.org/multipage/custom-elements.html#custom-elements-core-concepts) (4.13.3 Core concepts; checked 2026-12-03):

> their defined name is used as the value of the is attribute, which therefore must be a valid custom element name

> name contains a U+002D (-); and

## Expected result

Valid. `x-y` begins with a small letter and contains a hyphen. This is the valid twin of `button-is-no-hyphen`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i button-is-custom-name.epub -u --advisory` | no findings; VALID | `button-is-custom-name.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck button-is-custom-name.epub -u` | no findings; VALID | `button-is-custom-name.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button" is="x-y">Start</button></p>`.

## History

- 2026-12-03: First version.
