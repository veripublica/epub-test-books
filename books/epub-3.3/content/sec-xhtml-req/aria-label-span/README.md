# `aria-label` on a `span` with no role

- Book: `aria-label-span.epub`, built from the EPUB 3 template
- Built by: `scripts/epub-3.3/content/sec-xhtml-req/aria-label-span/build.py`
- Origin: built here
- Expected: invalid
- Marks: epubveri: missed; epubcheck: missed
- Asked for by: epubveri, after reading its content document rules against the specifications
- Issue: [#1275](https://github.com/veripublica/epub-test-books/issues/1275)
- Other clauses: HTML Living Standard `element-definitions`, ARIA in HTML `docconformance`, ARIA in HTML `docconformance-naming`

## About this book

This book is a set of epub-test-books, a library of small EPUB files that each show one rule or one defect.

In content.xhtml, a span with no role has aria-label. Everything else is the EPUB 3 template, which raises no finding.

Expected result: Invalid. Its role is generic, which cannot have a name from the author, and it has no other role. aria-label-span-button is the near miss.

## Question

In `content.xhtml`, a `span` with no `role` has `aria-label`. Does a validator reject it?

## Clause

EPUB 3.3, [`sec-xhtml-req`](https://www.w3.org/TR/epub-33/#sec-xhtml-req):

> MUST conform to the conformance criteria for all document constructs defined by [html] unless explicitly overridden in 6.1.4 HTML deviations and constraints.

HTML Living Standard, [`element-definitions`](https://html.spec.whatwg.org/multipage/dom.html#element-definitions) (checked 2027-01-01):

> Conformance requirements for use of ARIA role and aria-* attributes are defined in ARIA in HTML.

ARIA in HTML, [`el-span`](https://www.w3.org/TR/html-aria/#el-span):

> Naming Prohibited

ARIA in HTML, [`docconformance`](https://www.w3.org/TR/html-aria/#docconformance):

> Elements which are identified as Naming prohibited are those which authors MUST NOT specify an aria-label or aria-labelledby attribute, unless the element allows for its implicit role to be overwritten by an explicit WAI-ARIA role which allows naming from authors.

ARIA in HTML, [`docconformance-naming`](https://www.w3.org/TR/html-aria/#docconformance-naming):

> Authors MUST NOT specify aria-label or aria-labelledby on elements with implicit WAI-ARIA roles which cannot be named.

## Expected result

Invalid. Its role is `generic`, which cannot have a name from the author, and it has no other role. `aria-label-span-button` is the near miss.

## Verifier results

| Verifier | Command | Result | Output |
|----------|---------|--------|--------|
| epubveri 0.63.0 | `epubveri -i aria-label-span.epub -u --advisory` | no findings; VALID | `aria-label-span.epubveri-0.63.0.txt` |
| epubcheck 5.4.0 | `epubcheck aria-label-span.epub -u` | no findings; VALID | `aria-label-span.epubcheck-5.4.0.txt` |

Neither agrees with the expected result: neither reports an error.

- **epubveri: missed.** No upstream issue. epubveri asked for this set to write the rule.
- **epubcheck: missed.** No upstream issue.

## Build

`content.xhtml` holds `<p>Some <span aria-label="A name">text</span>.</p>`.

## History

- 2027-01-01: First version.
