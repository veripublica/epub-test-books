# A `div` with `inert` (valid)

- Book: `inert-attribute.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/inert-attribute/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#816](https://github.com/veripublica/epub-test-books/issues/816)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a div has inert="". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. inert is a global attribute, and a boolean attribute may be empty.

## Question

In `content.xhtml`, a `div` has `inert=""`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-inert-attribute`](https://html.spec.whatwg.org/multipage/interaction.html#the-inert-attribute) (6.3.2 The inert attribute; checked 2026-12-03):

> The inert attribute is a boolean attribute that indicates, by its presence, that the element and all its flat tree descendants which don't otherwise escape inertness (such as modal dialogs) are to be made inert by the user agent.

## Expected result

Valid. `inert` is a global attribute, and a boolean attribute may be empty.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i inert-attribute.epub -u --advisory` | no findings; VALID | `inert-attribute.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck inert-attribute.epub -u` | no findings; VALID | `inert-attribute.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div inert=""><p>Content.</p></div>`.

## History

- 2026-12-03: First version.
