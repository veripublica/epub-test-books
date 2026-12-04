# A color `input` whose value is not a color

- Book: `input-color-unknown.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-color-unknown/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#865](https://github.com/veripublica/epub-test-books/issues/865)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type color has value="notacolor". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. notacolor is no CSS color. input-color-name is the valid twin.

## Question

In `content.xhtml`, an `input` of type `color` has `value="notacolor"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`color-state-(type=color)`](https://html.spec.whatwg.org/multipage/input.html#color-state-%28type=color%29) (4.10.5.1.14 Color state (type=color); checked 2026-12-03):

> The value attribute, if specified and not the empty string, must have a value that is a CSS color.

## Expected result

Invalid. `notacolor` is no CSS color. `input-color-name` is the valid twin.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-color-unknown.epub -u --advisory` | ERROR RSC-005; INVALID | `input-color-unknown.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-color-unknown.epub -u` | ERROR RSC-005; INVALID | `input-color-unknown.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="color" value="notacolor" aria-label="Color"/></p>`.

## History

- 2026-12-03: First version.
