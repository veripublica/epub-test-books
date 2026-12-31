# A `label` that names the input it holds (valid)

- Book: `label-for-own-input.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/label-for-own-input/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1247](https://github.com/veripublica/epub-test-books/issues/1247)
- Other clauses: HTML Living Standard `the-label-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a label holds an input and has its id in for. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. The input in the label is the one that the label names. This is the near miss of label-for-other-input.

## Question

In `content.xhtml`, a `label` holds an input and has its `id` in `for`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-label-element`](https://html.spec.whatwg.org/multipage/forms.html#the-label-element) (checked 2027-01-01):

> Phrasing content, but with no descendant labelable elements unless it is the element's labeled control, and no descendant label elements.

## Expected result

Valid. The input in the label is the one that the label names. This is the near miss of `label-for-other-input`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i label-for-own-input.epub -u --advisory` | no findings; VALID | `label-for-own-input.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck label-for-own-input.epub -u` | no findings; VALID | `label-for-own-input.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><label for="q">Name <input type="text" id="q"/></label></p>`.

## History

- 2027-01-01: First version.
