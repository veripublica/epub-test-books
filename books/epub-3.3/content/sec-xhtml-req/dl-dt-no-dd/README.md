# A `dl` with a `dt` and no `dd`

- Book: `dl-dt-no-dd.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/dl-dt-no-dd/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#873](https://github.com/veripublica/epub-test-books/issues/873)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a dl holds one dt and nothing else. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A group ends in one or more dd elements, and there is none.

## Question

In `content.xhtml`, a `dl` holds one `dt` and nothing else. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-dl-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-dl-element) (4.4.9 The dl element; checked 2026-12-03):

> Either: Zero or more groups each consisting of one or more dt elements followed by one or more dd elements, optionally intermixed with script-supporting elements.

> Or: One or more div elements, optionally intermixed with script-supporting elements.

## Expected result

Invalid. A group ends in one or more `dd` elements, and there is none.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i dl-dt-no-dd.epub -u --advisory` | ERROR RSC-005; INVALID | `dl-dt-no-dd.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck dl-dt-no-dd.epub -u` | ERROR RSC-005; INVALID | `dl-dt-no-dd.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<dl><dt>Word</dt></dl>`.

## History

- 2026-12-03: First version.
