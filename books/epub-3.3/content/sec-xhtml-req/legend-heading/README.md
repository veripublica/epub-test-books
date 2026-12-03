# An `h2` in a `legend` (valid)

- Book: `legend-heading.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/legend-heading/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#870](https://github.com/veripublica/epub-test-books/issues/870)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a legend holds an h2. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. h2 is heading content, and legend may hold it.

## Question

In `content.xhtml`, a `legend` holds an `h2`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-legend-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-legend-element) (4.10.16 The legend element; checked 2026-12-03):

> Phrasing content, optionally intermixed with heading content.

## Expected result

Valid. `h2` is heading content, and `legend` may hold it.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i legend-heading.epub -u --advisory` | no findings; VALID | `legend-heading.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck legend-heading.epub -u` | no findings; VALID | `legend-heading.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<fieldset><legend><h2>Colors</h2></legend><p>Red and blue.</p></fieldset>`.

## History

- 2026-12-03: First version.
