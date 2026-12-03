# A `datalist` with text beside its options

- Book: `datalist-text-and-option.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/datalist-text-and-option/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#803](https://github.com/veripublica/epub-test-books/issues/803)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a datalist holds text and an option. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Text fits only the first content model and an option child only the second, and a datalist has one or the other.

## Question

In `content.xhtml`, a `datalist` holds text and an `option`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-datalist-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-datalist-element) (4.10.8 The datalist element; checked 2026-12-03):

> Either: phrasing content.

> Or: Zero or more option and script-supporting elements.

## Expected result

Invalid. Text fits only the first content model and an `option` child only the second, and a `datalist` has one or the other.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i datalist-text-and-option.epub -u --advisory` | ERROR RSC-005; INVALID | `datalist-text-and-option.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck datalist-text-and-option.epub -u` | no findings; VALID | `datalist-text-and-option.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><input type="text" list="colors" aria-label="Color"/></p> <datalist id="colors">Colors: <option value="Red"></option></datalist>`.

## History

- 2026-12-03: First version.
