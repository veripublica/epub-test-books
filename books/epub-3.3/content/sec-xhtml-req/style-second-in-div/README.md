# A `style` as the second child of a `div`

- Book: `style-second-in-div.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/style-second-in-div/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1215](https://github.com/veripublica/epub-test-books/issues/1215)
- Other clauses: HTML Living Standard `the-style-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a style follows a p in a div. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. In the body, HTML allows style only as the first child of its parent. This is the near miss of style-first-in-div.

## Question

In `content.xhtml`, a `style` follows a `p` in a `div`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-style-element`](https://html.spec.whatwg.org/multipage/semantics.html#the-style-element) (checked 2027-01-01):

> Where metadata content is expected.

> In a noscript element that is a child of a head element.

> Where flow content is expected, as the first child of its parent.

## Expected result

Invalid. In the body, HTML allows `style` only as the first child of its parent. This is the near miss of `style-first-in-div`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i style-second-in-div.epub -u --advisory` | ERROR RSC-005; INVALID | `style-second-in-div.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck style-second-in-div.epub -u` | ERROR RSC-005; INVALID | `style-second-in-div.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<div><p>Content.</p><style>p { color: black; }</style></div>`.

## History

- 2027-01-01: First version.
