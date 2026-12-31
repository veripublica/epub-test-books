# A `span` inside a link (valid)

- Book: `span-in-link.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/span-in-link/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1244](https://github.com/veripublica/epub-test-books/issues/1244)
- Other clauses: HTML Living Standard `the-a-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a with href holds a span with no tabindex. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A span is not interactive content and has no tabindex. This is the near miss of tabindex-in-link.

## Question

In `content.xhtml`, an `a` with `href` holds a `span` with no `tabindex`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-a-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element) (checked 2027-01-01):

> Transparent, but there must be no interactive content descendant, a element descendant, or descendant with the tabindex attribute specified.

## Expected result

Valid. A `span` is not interactive content and has no `tabindex`. This is the near miss of `tabindex-in-link`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i span-in-link.epub -u --advisory` | no findings; VALID | `span-in-link.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck span-in-link.epub -u` | no findings; VALID | `span-in-link.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<p><a href="about.xhtml"><span>About this book</span></a></p>`.

## History

- 2027-01-01: First version.
