# An `li` with `value` in a `ul`

- Book: `li-value-in-ul.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/li-value-in-ul/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#878](https://github.com/veripublica/epub-test-books/issues/878)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an li of a ul has value="3". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. value is an attribute of li only outside ul and menu.

## Question

In `content.xhtml`, an `li` of a `ul` has `value="3"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-li-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-li-element) (4.4.8 The li element; checked 2026-12-03):

> If the element is not a child of an ul or menu element: value — Ordinal value of the list item

## Expected result

Invalid. `value` is an attribute of `li` only outside `ul` and `menu`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i li-value-in-ul.epub -u --advisory` | ERROR RSC-005; INVALID | `li-value-in-ul.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck li-value-in-ul.epub -u` | ERROR RSC-005; INVALID | `li-value-in-ul.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<ul><li value="3">Three</li></ul>`.

## History

- 2026-12-03: First version.
