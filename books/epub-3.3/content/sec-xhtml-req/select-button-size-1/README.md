# A `button` in a `select` with `size="1"` (valid)

- Book: `select-button-size-1.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-button-size-1/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#802](https://github.com/veripublica/epub-test-books/issues/802)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has size="1" and a button before its options. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. With a display size of 1 and no multiple, the select is a drop-down box. This is the valid twin of select-button-size-2.

## Question

In `content.xhtml`, a `select` has `size="1"` and a `button` before its options. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> Zero or one button elements if the select is a drop-down box, followed by zero or more option elements, optgroup elements, hr elements, script-supporting elements, noscript elements, or div elements.

HTML Living Standard, [`the-select-element-2`](https://html.spec.whatwg.org/multipage/rendering.html#the-select-element-2) (15.5.16 The select element; checked 2026-12-03):

> A select element is either a list box or a drop-down box, depending on its attributes.

> A select element whose multiple attribute is absent is expected to render as a single-select drop-down box if its display size is 1, or as a single-select list box if its display size is greater than 1.

## Expected result

Valid. With a display size of 1 and no `multiple`, the `select` is a drop-down box. This is the valid twin of `select-button-size-2`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i select-button-size-1.epub -u --advisory` | no findings; VALID | `select-button-size-1.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-button-size-1.epub -u` | no findings; VALID | `select-button-size-1.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select size="1" aria-label="Color"><button type="button">Choose</button><option>Red</option><option>Blue</option></select></p>`.

## History

- 2026-12-03: First version.
