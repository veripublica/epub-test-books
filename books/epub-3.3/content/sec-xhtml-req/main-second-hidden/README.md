# Two `main` elements, one of them hidden (valid)

- Book: `main-second-hidden.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/main-second-hidden/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1305](https://github.com/veripublica/epub-test-books/issues/1305)
- Other clauses: HTML Living Standard `the-main-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, body holds two main elements, and the second has hidden. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. Only one main has no hidden attribute. This is the near miss of main-twice.

## Question

In `content.xhtml`, `body` holds two `main` elements, and the second has `hidden`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-main-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-main-element) (checked 2027-01-01):

> A document must not have more than one main element that does not have the hidden attribute specified.

## Expected result

Valid. Only one `main` has no `hidden` attribute. This is the near miss of `main-twice`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i main-second-hidden.epub -u --advisory` | no findings; VALID | `main-second-hidden.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck main-second-hidden.epub -u` | no findings; VALID | `main-second-hidden.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<main><h1>Content</h1><p>The first main part.</p></main><main hidden=""><p>The second main part.</p></main>`.

## History

- 2027-01-01: First version.
