# An `a` without `href` inside a `button` (valid)

- Book: `link-no-href-in-button.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/link-no-href-in-button/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1213](https://github.com/veripublica/epub-test-books/issues/1213)
- Other clauses: HTML Living Standard `the-button-element`, HTML Living Standard `interactive-content`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a button holds an a that has no href. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. An a is interactive content only if it has an href, and this one has none.

## Question

In `content.xhtml`, a `button` holds an `a` that has no `href`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-button-element`](https://html.spec.whatwg.org/multipage/form-elements.html#the-button-element) (checked 2027-01-01):

> Phrasing content, but there must be no interactive content descendant and no descendant with the tabindex attribute specified.

HTML Living Standard, [`interactive-content`](https://html.spec.whatwg.org/multipage/dom.html#interactive-content) (checked 2027-01-01):

> Interactive content is content that is specifically intended for user interaction.

> a (if the href attribute is present)

## Expected result

Valid. An `a` is interactive content only if it has an `href`, and this one has none.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i link-no-href-in-button.epub -u --advisory` | ERROR RSC-005; INVALID | `link-no-href-in-button.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck link-no-href-in-button.epub -u` | ERROR RSC-005; INVALID | `link-no-href-in-button.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<p><button type="button"><a>More</a></button></p>`.

## History

- 2027-01-01: First version.
