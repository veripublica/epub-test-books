# A `slot` element (valid)

- Book: `slot-element.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/slot-element/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML attributes outside forms it checks since 0.54.0
- Issue: [#822](https://github.com/veripublica/epub-test-books/issues/822)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

content.xhtml has a slot element inside a paragraph. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. slot may stand where phrasing content is expected, and a paragraph holds phrasing content. Outside a shadow tree it shows its own content.

## Question

`content.xhtml` has a `slot` element inside a paragraph. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-slot-element`](https://html.spec.whatwg.org/multipage/scripting.html#the-slot-element) (4.12.4 The slot element; checked 2026-12-03):

> Where phrasing content is expected.

## Expected result

Valid. `slot` may stand where phrasing content is expected, and a paragraph holds phrasing content. Outside a shadow tree it shows its own content.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.58.0 | `epubveri -i slot-element.epub -u --advisory` | no findings; VALID | `slot-element.epubveri-0.58.0.txt` |
| epubcheck 5.4.0 | `epubcheck slot-element.epub -u` | no findings; VALID | `slot-element.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><slot name="word">Content.</slot></p>`.

## History

- 2026-12-03: First version.
