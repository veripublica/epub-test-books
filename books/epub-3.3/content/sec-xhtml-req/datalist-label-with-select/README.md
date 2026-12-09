# A `datalist` whose `label` holds a `select` (valid)

- Book: `datalist-label-with-select.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/datalist-label-with-select/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#805](https://github.com/veripublica/epub-test-books/issues/805)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a datalist holds a label, and the options are in a select inside that label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. label is phrasing content, so the first content model fits, and the options are not children of the datalist. HTML's own example uses this shape for older browsers.

## Question

In `content.xhtml`, a `datalist` holds a `label`, and the options are in a `select` inside that `label`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-datalist-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-datalist-element) (4.10.8 The datalist element; checked 2026-12-03):

> Either: phrasing content.

> Or: Zero or more option and script-supporting elements.

## Expected result

Valid. `label` is phrasing content, so the first content model fits, and the options are not children of the `datalist`. HTML's own example uses this shape for older browsers.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i datalist-label-with-select.epub -u --advisory` | no findings; VALID | `datalist-label-with-select.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck datalist-label-with-select.epub -u` | no findings; VALID | `datalist-label-with-select.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" list="colors" aria-label="Color"/></p> <datalist id="colors"><label>or choose: <select><option value="Red">Red</option></select></label></datalist>`.

## History

- 2026-12-03: First version.
