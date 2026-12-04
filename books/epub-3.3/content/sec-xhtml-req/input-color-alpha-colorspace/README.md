# A color `input` with `alpha` and `colorspace` (valid)

- Book: `input-color-alpha-colorspace.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/input-color-alpha-colorspace/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#765](https://github.com/veripublica/epub-test-books/issues/765)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an input of type color has alpha and colorspace="display-p3". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML defines both attributes for the color state, and display-p3 is a keyword of colorspace.

## Question

In `content.xhtml`, an `input` of type `color` has `alpha` and `colorspace="display-p3"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`color-state-(type=color)`](https://html.spec.whatwg.org/multipage/input.html#color-state-%28type=color%29) (4.10.5.1.14 Color state (type=color); checked 2026-12-03):

> The alpha attribute is a boolean attribute.

> The colorspace attribute indicates the color space of the serialized CSS color.

## Expected result

Valid. HTML defines both attributes for the color state, and `display-p3` is a keyword of `colorspace`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.55.0 | `epubveri -i input-color-alpha-colorspace.epub -u --advisory` | no findings; VALID | `input-color-alpha-colorspace.epubveri-0.55.0.txt` |
| epubcheck 5.4.0 | `epubcheck input-color-alpha-colorspace.epub -u` | no findings; VALID | `input-color-alpha-colorspace.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="color" value="#808080" alpha="" colorspace="display-p3" aria-label="Color"/></p>`.

## History

- 2026-12-03: First version.
