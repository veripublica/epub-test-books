# An element with `tabindex` inside a link

- Book: `tabindex-in-link.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/tabindex-in-link/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1242](https://github.com/veripublica/epub-test-books/issues/1242)
- Other clauses: HTML Living Standard `the-a-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a with href holds a span with tabindex. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. A link may hold no element with tabindex, whatever its value. span-in-link is the near miss.

## Question

In `content.xhtml`, an `a` with `href` holds a `span` with `tabindex`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-a-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element) (checked 2027-01-01):

> Transparent, but there must be no interactive content descendant, a element descendant, or descendant with the tabindex attribute specified.

## Expected result

Invalid. A link may hold no element with `tabindex`, whatever its value. `span-in-link` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i tabindex-in-link.epub -u --advisory` | no findings; VALID | `tabindex-in-link.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck tabindex-in-link.epub -u` | no findings; VALID | `tabindex-in-link.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p><a href="about.xhtml"><span tabindex="0">About this book</span></a></p>`.

## History

- 2027-01-01: First version.
