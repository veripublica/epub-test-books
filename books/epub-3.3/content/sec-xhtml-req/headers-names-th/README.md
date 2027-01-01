# A table cell whose `headers` names a `th` (valid)

- Book: `headers-names-th.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/headers-names-th/build.py`
- Origin: built here
- Expected: valid
- Marks: none
- Asked for by: the maintainer, to cover rules of HTML that no set had
- Issue: [#1300](https://github.com/veripublica/epub-test-books/issues/1300)
- Other clauses: HTML Living Standard `attributes-common-to-td-and-th-elements`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a td has headers="year", the id of a th in the same table. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. This is what HTML asks for. This is the near miss of headers-names-no-cell.

## Question

In `content.xhtml`, a `td` has `headers="year"`, the `id` of a `th` in the same table. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`attributes-common-to-td-and-th-elements`](https://html.spec.whatwg.org/multipage/tables.html#attributes-common-to-td-and-th-elements) (checked 2027-01-01):

> The headers attribute, if specified, must contain a string consisting of an unordered set of unique space-separated tokens, none of which are identical to another token and each of which must have the value of an ID of a th element taking part in the same table as the td or th element (as defined by the table model).

## Expected result

Valid. This is what HTML asks for. This is the near miss of `headers-names-no-cell`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i headers-names-th.epub -u --advisory` | no findings; VALID | `headers-names-th.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck headers-names-th.epub -u` | no findings; VALID | `headers-names-th.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

## Build

`content.xhtml` holds `<table><tr><th id="year">Year</th></tr><tr><td headers="year">2026</td></tr></table>`.

## History

- 2027-01-01: First version.
