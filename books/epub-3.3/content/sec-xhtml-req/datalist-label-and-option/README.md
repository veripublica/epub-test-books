# A `datalist` with a `label` beside its options

- Book: `datalist-label-and-option.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/datalist-label-and-option/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#804](https://github.com/veripublica/epub-test-books/issues/804)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a datalist holds a label and an option, side by side. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. label is phrasing content and fits only the first content model. An option child fits only the second, and a datalist has one or the other.

## Question

In `content.xhtml`, a `datalist` holds a `label` and an `option`, side by side. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-datalist-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-datalist-element) (4.10.8 The datalist element; checked 2026-12-03):

> Either: phrasing content.

> Or: Zero or more option and script-supporting elements.

## Expected result

Invalid. `label` is phrasing content and fits only the first content model. An `option` child fits only the second, and a `datalist` has one or the other.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i datalist-label-and-option.epub -u --advisory` | ERROR RSC-005; INVALID | `datalist-label-and-option.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck datalist-label-and-option.epub -u` | no findings; VALID | `datalist-label-and-option.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" list="colors" aria-label="Color"/></p> <datalist id="colors"><label>Colors</label><option value="Red"></option></datalist>`.

## History

- 2026-12-03: First version.
