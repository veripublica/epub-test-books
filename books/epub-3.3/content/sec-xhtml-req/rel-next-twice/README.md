# The same keyword twice in `rel`

- Book: `rel-next-twice.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/rel-next-twice/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: the maintainer, after the answers in w3c/epub-specs Discussion #3152
- Issue: [#1296](https://github.com/veripublica/epub-test-books/issues/1296)
- Other clauses: HTML Living Standard `linkTypes`, HTML+RDFa 1.1 `document-conformance`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a element that links to about.xhtml has rel="next next". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. HTML forbids a repeated keyword in rel, and HTML+RDFa keeps the mandatory rules of HTML. The problem is harmless, so a checker may choose to report it as a warning.

## Question

In `content.xhtml`, an `a` element that links to `about.xhtml` has `rel="next next"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`linkTypes`](https://html.spec.whatwg.org/multipage/links.html#linkTypes) (checked 2027-01-01):

> Except where otherwise specified, a keyword must not be specified more than once per rel attribute.

HTML+RDFa 1.1, [`document-conformance`](https://www.w3.org/TR/html-rdfa/#document-conformance):

> All document conformance requirements stated as mandatory in the HTML5 specification MUST be met.

## Expected result

Invalid. HTML forbids a repeated keyword in rel, and HTML+RDFa keeps the mandatory rules of HTML. The problem is harmless, so a checker may choose to report it as a warning.

The question was asked in [w3c/epub-specs Discussion #3152](https://github.com/w3c/epub-specs/discussions/3152). Both answers read the repeated keyword as breaking the rule. One of them, from a member of the W3C team, finds an error too strict and a warning enough, because in RDFa the repetition only gives the same statement twice. `rel-icon-on-a` is the set for a `rel` value that RDFa makes valid.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i rel-next-twice.epub -u --advisory` | no findings; VALID | `rel-next-twice.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck rel-next-twice.epub -u` | no findings; VALID | `rel-next-twice.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><a href="about.xhtml" rel="next next">About this book</a></p>`.

## History

- 2027-01-01: First version.
