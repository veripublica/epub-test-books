# A `menu` inside a link (valid)

- Book: `menu-in-link.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/menu-in-link/build.py`
- Origin: built here
- Expected: valid
- Marks: epubveri: wrong error; epubcheck: wrong error
- Asked for by: epubveri, after reading its RSC-005 rules against the specifications
- Issue: [#1211](https://github.com/veripublica/epub-test-books/issues/1211)
- Other clauses: HTML Living Standard `the-a-element`, HTML Living Standard `interactive-content`, HTML Living Standard `the-menu-element`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, an a with href holds a menu. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Valid. A link may not hold interactive content, and menu is not in HTML's list of it. button-in-link is the near miss.

## Question

In `content.xhtml`, an `a` with `href` holds a `menu`. Does a validator accept it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`the-a-element`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element) (checked 2027-01-01):

> Transparent, but there must be no interactive content descendant, a element descendant, or descendant with the tabindex attribute specified.

HTML Living Standard, [`interactive-content`](https://html.spec.whatwg.org/multipage/dom.html#interactive-content) (checked 2027-01-01):

> Interactive content is content that is specifically intended for user interaction.

> a (if the href attribute is present)

HTML Living Standard, [`the-menu-element`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-menu-element) (checked 2027-01-01):

> The menu element is simply a semantic alternative to ul to express an unordered list of commands (a "toolbar").

## Expected result

Valid. A link may not hold interactive content, and `menu` is not in HTML's list of it. `button-in-link` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i menu-in-link.epub -u --advisory` | ERROR RSC-005; INVALID | `menu-in-link.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck menu-in-link.epub -u` | ERROR RSC-005; INVALID | `menu-in-link.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: both report ERROR RSC-005.

- **epubveri: wrong error.** No upstream issue. epubveri asked for this set to correct it.
- **epubcheck: wrong error.** No upstream issue.

Every epubveri finding here is in its default output. None is an `--advisory` finding.

## Build

`content.xhtml` holds `<a href="about.xhtml"><menu><li>About this book</li></menu></a>`.

## History

- 2027-01-01: First version.
