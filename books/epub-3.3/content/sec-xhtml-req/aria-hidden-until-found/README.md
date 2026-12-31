# `aria-hidden="true"` with `hidden="until-found"`

- Book: `aria-hidden-until-found.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-hidden-until-found/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1294](https://github.com/veripublica/epub-test-books/issues/1294)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance-attr`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a p has hidden="until-found" and aria-hidden="true". Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. ARIA in HTML forbids the pair: text that a search in the page can show would stay hidden from assistive technology.

## Question

In `content.xhtml`, a `p` has `hidden="until-found"` and `aria-hidden="true"`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`docconformance-attr`](https://www.w3.org/TR/html-aria/#docconformance-attr):

> authors MUST NOT use aria-hidden="true" on any element which also has the hidden attribute specified in the Hidden Until Found state.

## Expected result

Invalid. ARIA in HTML forbids the pair: text that a search in the page can show would stay hidden from assistive technology.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-hidden-until-found.epub -u --advisory` | no findings; VALID | `aria-hidden-until-found.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-hidden-until-found.epub -u` | no findings; VALID | `aria-hidden-until-found.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p hidden="until-found" aria-hidden="true">Content.</p>`.

## History

- 2027-01-01: First version.
