# A `details` without `summary`

- Book: `details-no-summary.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/details-no-summary/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#875](https://github.com/veripublica/epub-test-books/issues/875)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a details holds a paragraph and no summary. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The content model begins with one summary. Browsers show a label of their own when it is missing, but that is a rule for browsers.

## Question

In `content.xhtml`, a `details` holds a paragraph and no `summary`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-details-element`](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-details-element) (4.11.1 The details element; checked 2026-12-03):

> One summary element followed by flow content.

## Expected result

Invalid. The content model begins with one `summary`. Browsers show a label of their own when it is missing, but that is a rule for browsers.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i details-no-summary.epub -u --advisory` | ERROR RSC-005; INVALID | `details-no-summary.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck details-no-summary.epub -u` | ERROR RSC-005; INVALID | `details-no-summary.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<details><p>A note.</p></details>`.

## History

- 2026-12-03: First version.
