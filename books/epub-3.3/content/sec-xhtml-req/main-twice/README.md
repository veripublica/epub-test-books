# Two visible `main` elements

- Book: `main-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/main-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1304](https://github.com/veripublica/epub-test-books/issues/1304)
- Other clauses: HTML Living Standard `the-main-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, body holds two main elements, and neither has hidden. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A document must not have more than one main without hidden. main-second-hidden is the near miss.

## Question

In `content.xhtml`, `body` holds two `main` elements, and neither has `hidden`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-main-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-main-element) (checked 2027-01-01):

> A document must not have more than one main element that does not have the hidden attribute specified.

## Expected result

Invalid. A document must not have more than one `main` without `hidden`. `main-second-hidden` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i main-twice.epub -u --advisory` | no findings; VALID | `main-twice.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck main-twice.epub -u` | no findings; VALID | `main-twice.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<main><h1>Content</h1><p>The first main part.</p></main><main><p>The second main part.</p></main>`.

## History

- 2027-01-01: First version.
