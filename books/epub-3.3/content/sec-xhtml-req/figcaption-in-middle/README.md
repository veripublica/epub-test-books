# A `figcaption` between two paragraphs

- Book: `figcaption-in-middle.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/figcaption-in-middle/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#874](https://github.com/veripublica/epub-test-books/issues/874)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a figure holds a paragraph, a figcaption and another paragraph. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. The figcaption comes first or last.

## Question

In `content.xhtml`, a `figure` holds a paragraph, a `figcaption` and another paragraph. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-figure-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-figure-element) (4.4.12 The figure element; checked 2026-12-03):

> Either: one figcaption element followed by flow content.

> Or: flow content followed by one figcaption element.

> Or: flow content.

## Expected result

Invalid. The `figcaption` comes first or last.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i figcaption-in-middle.epub -u --advisory` | ERROR RSC-005; INVALID | `figcaption-in-middle.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck figcaption-in-middle.epub -u` | ERROR RSC-005; INVALID | `figcaption-in-middle.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<figure> <p>One.</p> <figcaption>Numbers</figcaption> <p>Two.</p> </figure>`.

## History

- 2026-12-03: First version.
