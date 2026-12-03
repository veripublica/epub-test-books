# A color `input` with a color name as its value (valid)

- Book: `input-color-name.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-color-name/build.py`
- Origin: built here
- Expected: valid
- Marks: epubcheck: wrong error
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#766](https://github.com/veripublica/epub-test-books/issues/766)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type color has value="red". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. red is a CSS color. HTML once asked for seven characters such as #ff0000 here, and no longer does.

## Question

In `content.xhtml`, an `input` of type `color` has `value="red"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`color-state-(type=color)`](https://html.spec.whatwg.org/multipage/input.html#color-state-%28type=color%29) (4.10.5.1.14 Color state (type=color); checked 2026-12-03):

> The value attribute, if specified and not the empty string, must have a value that is a CSS color.

## Expected result

Valid. `red` is a CSS color. HTML once asked for seven characters such as `#ff0000` here, and no longer does.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i input-color-name.epub -u --advisory` | no findings; VALID | `input-color-name.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-color-name.epub -u` | ERROR RSC-005; INVALID | `input-color-name.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports ERROR RSC-005.

- **epubcheck: wrong error.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="color" value="red" aria-label="Color"/></p>`.

## History

- 2026-12-03: First version.
