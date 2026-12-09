# A `textarea` with `rows="0"`

- Book: `textarea-rows-zero.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/textarea-rows-zero/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML form markup it checks since 0.54.0
- Issue: [#774](https://github.com/veripublica/epub-test-books/issues/774)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a textarea has rows="0". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. 0 is not greater than zero.

## Question

In `content.xhtml`, a `textarea` has `rows="0"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-textarea-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-textarea-element) (4.10.11 The textarea element; checked 2026-12-03):

> If the rows attribute is specified, its value must be a valid non-negative integer greater than zero.

## Expected result

Invalid. 0 is not greater than zero.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i textarea-rows-zero.epub -u --advisory` | ERROR RSC-005; INVALID | `textarea-rows-zero.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck textarea-rows-zero.epub -u` | ERROR RSC-005; INVALID | `textarea-rows-zero.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><textarea rows="0" aria-label="Note"></textarea></p>`.

## History

- 2026-12-03: First version.
