# A `style` as the first child of a `div` (valid)

- Book: `style-first-in-div.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/style-first-in-div/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1214](https://github.com/veripublica/epub-test-books/issues/1214)
- Other clauses: HTML Living Standard `the-style-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a style is the first child of a div. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. HTML allows style where flow content is expected, as the first child of its parent. style-second-in-div is the near miss.

## Question

In `content.xhtml`, a `style` is the first child of a `div`. Does a validator accept it in the body?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-style-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-style-element) (checked 2027-01-01):

> Where metadata content is expected.

> In a noscript element that is a child of a head element.

> Where flow content is expected, as the first child of its parent.

## Expected result

Valid. HTML allows `style` where flow content is expected, as the first child of its parent. `style-second-in-div` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i style-first-in-div.epub -u --advisory` | ERROR RSC-005; INVALID | `style-first-in-div.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-first-in-div.epub -u` | ERROR RSC-005; INVALID | `style-first-in-div.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div><style>p { color: black; }</style><p>Content.</p></div>`.

## History

- 2027-01-01: First version.
