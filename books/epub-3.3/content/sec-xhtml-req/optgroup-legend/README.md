# An `optgroup` with a `legend` in place of `label` (valid)

- Book: `optgroup-legend.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/optgroup-legend/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#788](https://github.com/veripublica/epub-test-books/issues/788)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an optgroup has a legend child and no label attribute. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. label is required only when there is no legend. This is the valid twin of optgroup-no-label.

## Question

In `content.xhtml`, an `optgroup` has a `legend` child and no `label` attribute. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-optgroup-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-optgroup-element) (4.10.9 The optgroup element; checked 2026-12-03):

> The label attribute must be specified if the optgroup has no child legend element.

HTML Living Standard, [`the-optgroup-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-optgroup-element) (4.10.9 The optgroup element; checked 2026-12-03):

> Zero or one legend element followed by zero or more option elements, script-supporting elements, noscript elements, or div elements.

## Expected result

Valid. `label` is required only when there is no `legend`. This is the valid twin of `optgroup-no-label`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i optgroup-legend.epub -u --advisory` | no findings; VALID | `optgroup-legend.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck optgroup-legend.epub -u` | no findings; VALID | `optgroup-legend.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select aria-label="Color"> <optgroup><legend>Warm</legend><option>Red</option></optgroup> </select></p>`.

## History

- 2026-12-03: First version.
