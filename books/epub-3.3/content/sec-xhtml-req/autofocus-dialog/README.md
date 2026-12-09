# Two elements with `autofocus`, one of them in a `dialog` (valid)

- Book: `autofocus-dialog.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/autofocus-dialog/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#867](https://github.com/veripublica/epub-test-books/issues/867)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button has autofocus, and so has a button inside a dialog. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A dialog is a scoping root of its own, so the two buttons have different ones. This is the valid twin of autofocus-twice.

## Question

In `content.xhtml`, a button has `autofocus`, and so has a button inside a `dialog`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-autofocus-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-autofocus-attribute) (6.6.7 The autofocus attribute; checked 2026-12-03):

> There must not be two elements with the same nearest ancestor autofocus scoping root element that both have the autofocus attribute specified.

HTML Living Standard, [`the-autofocus-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-autofocus-attribute) (6.6.7 The autofocus attribute; checked 2026-12-03):

> When the autofocus attribute is specified on an element inside dialog elements or HTML elements whose popover attribute is set, then it will be focused when the dialog or popover becomes shown.

## Expected result

Valid. A `dialog` is a scoping root of its own, so the two buttons have different ones. This is the valid twin of `autofocus-twice`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i autofocus-dialog.epub -u --advisory` | no findings; VALID | `autofocus-dialog.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck autofocus-dialog.epub -u` | no findings; VALID | `autofocus-dialog.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button" autofocus="">One</button></p> <dialog><p><button type="button" autofocus="">Two</button></p></dialog>`.

## History

- 2026-12-03: First version.
