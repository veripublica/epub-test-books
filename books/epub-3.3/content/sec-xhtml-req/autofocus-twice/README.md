# Two elements with `autofocus` in one document

- Book: `autofocus-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/autofocus-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubcheck: missed
- Asked for by: epubveri, for the HTML attributes with a syntax of their own that it reads since 0.54.0
- Issue: [#866](https://github.com/veripublica/epub-test-books/issues/866)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, two buttons have autofocus. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Neither button is in a dialog or a popover, so both have the same scoping root, the document's root element.

## Question

In `content.xhtml`, two buttons have `autofocus`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-autofocus-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-autofocus-attribute) (6.6.7 The autofocus attribute; checked 2026-12-03):

> There must not be two elements with the same nearest ancestor autofocus scoping root element that both have the autofocus attribute specified.

## Expected result

Invalid. Neither button is in a dialog or a popover, so both have the same scoping root, the document's root element.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i autofocus-twice.epub -u --advisory` | ERROR RSC-005; INVALID | `autofocus-twice.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck autofocus-twice.epub -u` | no findings; VALID | `autofocus-twice.epubcheck-5.4.0.txt` |

epubveri agrees with the expected result. epubcheck does not: it reports nothing.

- **epubcheck: missed.** Upstream issue pending.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button" autofocus="">One</button> <button type="button" autofocus="">Two</button></p>`.

## History

- 2026-12-03: First version.
