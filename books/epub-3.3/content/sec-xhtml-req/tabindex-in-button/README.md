# An element with `tabindex` inside a `button`

- Book: `tabindex-in-button.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/tabindex-in-button/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1243](https://github.com/veripublica/epub-test-books/issues/1243)
- Other clauses: HTML Living Standard `the-button-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button holds a span with tabindex. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A button may hold no element with tabindex, whatever its value.

## Question

In `content.xhtml`, a `button` holds a `span` with `tabindex`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-button-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-button-element) (checked 2027-01-01):

> Phrasing content, but there must be no interactive content descendant and no descendant with the tabindex attribute specified.

## Expected result

Invalid. A button may hold no element with `tabindex`, whatever its value.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i tabindex-in-button.epub -u --advisory` | no findings; VALID | `tabindex-in-button.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck tabindex-in-button.epub -u` | no findings; VALID | `tabindex-in-button.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><button type="button"><span tabindex="0">More</span></button></p>`.

## History

- 2027-01-01: First version.
