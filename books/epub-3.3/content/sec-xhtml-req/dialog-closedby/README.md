# A `dialog` with `closedby` (valid)

- Book: `dialog-closedby.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/dialog-closedby/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#819](https://github.com/veripublica/epub-test-books/issues/819)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a dialog has closedby="any". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. any is a keyword of closedby.

## Question

In `content.xhtml`, a `dialog` has `closedby="any"`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-dialog-element`](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-dialog-element) (4.11.4 The dialog element; checked 2026-12-03):

> The closedby content attribute is an enumerated attribute with the following keywords and states:

## Expected result

Valid. `any` is a keyword of `closedby`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i dialog-closedby.epub -u --advisory` | no findings; VALID | `dialog-closedby.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck dialog-closedby.epub -u` | no findings; VALID | `dialog-closedby.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<dialog closedby="any" open=""><p>A note.</p></dialog>`.

## History

- 2026-12-03: First version.
