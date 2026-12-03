# A `button` in a `select` with `multiple`

- Book: `select-button-multiple.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/select-button-multiple/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#801](https://github.com/veripublica/epub-test-books/issues/801)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a select has multiple="" and a button before its options. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. With multiple and no size, the display size is 4. The select is a list box, and only a drop-down box may have a button.

## Question

In `content.xhtml`, a `select` has `multiple=""` and a `button` before its options. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-select-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-select-element) (4.10.7 The select element; checked 2026-12-03):

> Zero or one button elements if the select is a drop-down box, followed by zero or more option elements, optgroup elements, hr elements, script-supporting elements, noscript elements, or div elements.

HTML Living Standard, [`the-select-element-2`](https://html.spec.whatwg.org/multipage/rendering.html#the-select-element-2) (15.5.16 The select element; checked 2026-12-03):

> A select element is either a list box or a drop-down box, depending on its attributes.

> A select element whose multiple attribute is present is expected to render as a multi-select list box if its display size is greater than 1.

## Expected result

Invalid. With `multiple` and no `size`, the display size is 4. The `select` is a list box, and only a drop-down box may have a `button`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i select-button-multiple.epub -u --advisory` | ERROR RSC-005; INVALID | `select-button-multiple.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck select-button-multiple.epub -u` | no findings; VALID | `select-button-multiple.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** [w3c/epubcheck#1785](https://github.com/w3c/epubcheck/issues/1785).

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select multiple="" aria-label="Color"><button type="button">Choose</button><option>Red</option><option>Blue</option></select></p>`.

## History

- 2026-12-03: First version.
