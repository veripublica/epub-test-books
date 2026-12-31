# A `button` inside a link

- Book: `button-in-link.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/button-in-link/build.py`
- Origin: built here
- Expected: invalid
- Marks: none
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1212](https://github.com/veripublica/epub-test-books/issues/1212)
- Other clauses: HTML Living Standard `the-a-element`, HTML Living Standard `interactive-content`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a with href holds a button. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. button is interactive content, and a link may not hold any. This is the near miss of menu-in-link.

## Question

In `content.xhtml`, an `a` with `href` holds a `button`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-a-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element) (checked 2027-01-01):

> Transparent, but there must be no interactive content descendant, a element descendant, or descendant with the tabindex attribute specified.

HTML Living Standard, [`interactive-content`](https://html.spec.whatwg.org/multipage/dom.html#interactive-content) (checked 2027-01-01):

> Interactive content is content that is specifically intended for user interaction.

> button

## Expected result

Invalid. `button` is interactive content, and a link may not hold any. This is the near miss of `menu-in-link`.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i button-in-link.epub -u --advisory` | ERROR RSC-005; INVALID | `button-in-link.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck button-in-link.epub -u` | ERROR RSC-005; INVALID | `button-in-link.epubcheck-5.4.0.txt` |

Both agree with the expected result, so there is nothing to mark.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><a href="about.xhtml"><button type="button">About this book</button></a></p>`.

## History

- 2027-01-01: First version.
