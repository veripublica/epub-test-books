# An `optgroup` with neither `label` nor `legend`

- Book: `optgroup-no-label.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/optgroup-no-label/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#787](https://github.com/veripublica/epub-test-books/issues/787)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an optgroup has no label attribute and no legend child. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. With no legend, label is required.

## Question

In `content.xhtml`, an `optgroup` has no `label` attribute and no `legend` child. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-optgroup-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-optgroup-element) (4.10.9 The optgroup element; checked 2026-12-03):

> The label attribute must be specified if the optgroup has no child legend element.

## Expected result

Invalid. With no `legend`, `label` is required.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i optgroup-no-label.epub -u --advisory` | ERROR RSC-005; INVALID | `optgroup-no-label.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck optgroup-no-label.epub -u` | no findings; VALID | `optgroup-no-label.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><select aria-label="Color"> <optgroup><option>Red</option></optgroup> </select></p>`.

## History

- 2026-12-03: First version.
