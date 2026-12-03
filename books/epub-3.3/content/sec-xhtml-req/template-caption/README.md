# A `caption` directly in a `template` (valid)

- Book: `template-caption.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/template-caption/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, for the HTML and XHTML 1.1 content models it checks since 0.54.0
- Issue: [#872](https://github.com/veripublica/epub-test-books/issues/872)

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a template holds a caption with no table around it. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. What a template holds is markup to be used later, and HTML asks nothing of it. Outside a template, a caption needs a table.

## Question

In `content.xhtml`, a `template` holds a `caption` with no `table` around it. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-template-element`](https://html.spec.whatwg.org/multipage/scripting.html#the-template-element) (4.12.3 The template element; checked 2026-12-03):

> The template contents have no conformance requirements.

## Expected result

Valid. What a `template` holds is markup to be used later, and HTML asks nothing of it. Outside a `template`, a `caption` needs a `table`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.54.0 | `epubveri -i template-caption.epub -u --advisory` | no findings; VALID | `template-caption.epubveri-0.54.0.txt` |
| epubcheck 5.4.0 | `epubcheck template-caption.epub -u` | no findings; VALID | `template-caption.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark. They report the same messages.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p>Content.</p> <template><caption>Years</caption></template>`.

## History

- 2026-12-03: First version.
